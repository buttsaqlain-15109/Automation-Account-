import zipfile
import xml.etree.ElementTree as ET
import re
import csv
from collections import defaultdict

ns = {'main': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}

def get_cell_value(c, shared_strings):
    t = c.get('t')
    if t == 'inlineStr':
        is_tag = c.find('main:is', ns)
        if is_tag is not None:
            texts = [elem.text or '' for elem in is_tag.iter('{http://schemas.openxmlformats.org/spreadsheetml/2006/main}t')]
            return ''.join(texts)
        return ''
    elif t == 's':
        v = c.find('main:v', ns)
        if v is not None and v.text:
            idx = int(v.text)
            return shared_strings[idx] if idx < len(shared_strings) else ''
        return ''
    else:
        v = c.find('main:v', ns)
        return v.text if v is not None and v.text is not None else ''

def parse_xlsx(file_path):
    with zipfile.ZipFile(file_path, 'r') as z:
        shared_strings = []
        if 'xl/sharedStrings.xml' in z.namelist():
            tree = ET.fromstring(z.read('xl/sharedStrings.xml'))
            for si in tree.findall('main:si', ns):
                texts = [t.text or '' for t in si.iter('{http://schemas.openxmlformats.org/spreadsheetml/2006/main}t')]
                shared_strings.append(''.join(texts))
        
        sheet_tree = ET.fromstring(z.read('xl/worksheets/sheet1.xml'))
        sheet_data = sheet_tree.find('main:sheetData', ns)
        
        col_letters = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I']
        rows = []
        for row in sheet_data.findall('main:row', ns):
            r_idx = row.get('r')
            row_dict = {}
            for c in row.findall('main:c', ns):
                ref = c.get('r')
                val = get_cell_value(c, shared_strings)
                row_dict[ref] = val
            
            row_list = [row_dict.get(f'{col}{r_idx}', '') for col in col_letters]
            rows.append((int(r_idx), row_list))
    return rows

# Patterns for non-brand parentheticals that belong in Notes
KNOWN_PAREN_NOTES = [
    r'\+\s*IG\s*Post',
    r'\d{1,3}(?:,\d{3})*\s*Impressions',
    r'Author',
    r'DO-FOLLOW',
    r'Homepage\s*4\s*Weeks',
    r'Includes\s*Social\s*Post[s]?',
    r'Mention\s*\+\s*Quote',
    r'Mention',
    r'Profile\s*Post\s*Only',
    r'Sponsored',
    r'Syndicates?\s*(?:to|with|from)\s*.*',
    r'Syndication\s*from\s*.*',
]

def clean_name_and_notes(raw_name):
    # 1. Normalize <br> and variants to newlines
    text = re.sub(r'<br\s*/?>', '\n', raw_name, flags=re.I)
    lines = [l.strip() for l in text.split('\n') if l.strip()]
    if not lines:
        return '', ''
    
    base_name = lines[0]
    extracted_notes = []
    
    # 2. Extract notes from subsequent lines
    for line in lines[1:]:
        if 'StaffOn Hold' in line:
            extracted_notes.extend(['Staff', 'On Hold'])
        elif line:
            extracted_notes.append(line)
            
    # 3. Extract parenthetical notes from base_name
    def handle_parens(m):
        content = m.group(1).strip()
        for pat in KNOWN_PAREN_NOTES:
            if re.fullmatch(pat, content, flags=re.I):
                extracted_notes.append(content)
                return ''
        return m.group(0) # Keep geographic / edition parens like (Australia), (NL), (UK)
        
    cleaned_name = re.sub(r'\(([^)]+)\)', handle_parens, base_name)
    cleaned_name = re.sub(r'\s+', ' ', cleaned_name).strip()
    
    # Clean up notes list
    final_notes = []
    for n in extracted_notes:
        n_clean = re.sub(r'\s+', ' ', n).strip()
        if n_clean and n_clean not in final_notes:
            final_notes.append(n_clean)
            
    return cleaned_name, ', '.join(final_notes)

def normalize_price(val):
    if not val:
        return None
    try:
        # Strip currency symbols if any
        num_str = re.sub(r'[^\d.]', '', str(val))
        if not num_str:
            return None
        price = float(num_str)
        if price <= 0:
            return None
        # Format rounded to 2 decimals
        return f"{price:.2f}"
    except (ValueError, TypeError):
        return None

def normalize_sponsored(val):
    v = (val or '').strip().lower()
    if 'discrete' in v:
        return 'Discrete'
    elif 'yes' in v:
        return 'Yes'
    else:
        return 'No'

def normalize_dofollow(val):
    v = (val or '').strip().lower()
    if 'yes' in v or 'dofollow' in v:
        return 'Yes'
    else:
        return 'No'

def normalize_tat(val):
    if not val:
        return ''
    s = val.strip()
    # Normalize multiple whitespace and dashes
    s = re.sub(r'\s*-\s*', '-', s)
    s = re.sub(r'\s+', ' ', s)
    
    # Specific case normalizations
    # "1 days" -> "1 Day", "1 day" -> "1 Day", "3-5 days" -> "3-5 Days"
    patterns = [
        (r'\b1\s+days?\b', '1 Day'),
        (r'\b2\s+days?\b', '2 Days'),
        (r'\b3\s+days?\b', '3 Days'),
        (r'\b4\s+days?\b', '4 Days'),
        (r'\b5\s+days?\b', '5 Days'),
        (r'\b6\s+days?\b', '6 Days'),
        (r'\b7\s+days?\b', '7 Days'),
        (r'\b8\s+days?\b', '8 Days'),
        (r'\b1-3\s+days?\b', '1-3 Days'),
        (r'\b1-5\s+days?\b', '1-5 Days'),
        (r'\b2-3\s+days?\b', '2-3 Days'),
        (r'\b3-5\s+days?\b', '3-5 Days'),
        (r'\b4-5\s+days?\b', '4-5 Days'),
        (r'\b1\s+weeks?\b', '1 Week'),
        (r'\b2\s+weeks?\b', '2 Weeks'),
        (r'\b3\s+weeks?\b', '3 Weeks'),
        (r'\b1-2\s+weeks?\b', '1-2 Weeks'),
        (r'\b1-3\s+weeks?\b', '1-3 Weeks'),
        (r'\b2-3\s+weeks?\b', '2-3 Weeks'),
        (r'\b2-4\s+weeks?\b', '2-4 Weeks'),
        (r'\b3-4\s+weeks?\b', '3-4 Weeks'),
        (r'\b4-6\s+weeks?\b', '4-6 Weeks'),
        (r'\b24\s+hours?\b', '24 Hours'),
        (r'\b24-72\s+hrs?\b', '24-72 hrs'),
    ]
    for pat, rep in patterns:
        if re.search(pat, s, flags=re.I):
            s = re.sub(pat, rep, s, flags=re.I)
            break
    return s

def normalize_region(val):
    if not val:
        return ''
    # Replace <br> and newlines with comma-space
    text = re.sub(r'<br\s*/?>', '\n', val, flags=re.I)
    parts = [re.sub(r'\s+', ' ', p).strip() for p in re.split(r'[\r\n]+', text) if p.strip()]
    return ', '.join(parts)

def process_file(input_path='Sites15%.xlsx', output_path='clean.csv'):
    raw_rows = parse_xlsx(input_path)
    data_rows = raw_rows[1:]
    
    clean_rows = []
    dropped_missing_name = []
    dropped_zero_or_empty_price = []
    missing_da_or_dr = []
    
    for r_idx, r in data_rows:
        raw_name = r[0]
        raw_url = r[1]
        raw_price = r[2]
        raw_da = r[3]
        raw_dr = r[4]
        raw_tat = r[5]
        raw_region = r[6]
        raw_sponsored = r[7]
        raw_dofollow = r[8]
        
        name, notes = clean_name_and_notes(raw_name)
        if not name:
            dropped_missing_name.append((r_idx, r))
            continue
            
        price = normalize_price(raw_price)
        if price is None:
            dropped_zero_or_empty_price.append((r_idx, r))
            continue
            
        url = raw_url.strip()
        da = raw_da.strip()
        dr = raw_dr.strip()
        tat = normalize_tat(raw_tat)
        region = normalize_region(raw_region)
        sponsored = normalize_sponsored(raw_sponsored)
        dofollow = normalize_dofollow(raw_dofollow)
        
        if not da or not dr:
            missing_da_or_dr.append((r_idx, name, da, dr))
            
        clean_rows.append({
            'Name': name,
            'URL': url,
            'Price': price,
            'DA': da,
            'DR': dr,
            'TAT': tat,
            'Region': region,
            'Sponsored': sponsored,
            'DoFollow': dofollow,
            'Notes': notes
        })
        
    # Write clean.csv
    fieldnames = ['Name', 'URL', 'Price', 'DA', 'DR', 'TAT', 'Region', 'Sponsored', 'DoFollow', 'Notes']
    with open(output_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for cr in clean_rows:
            writer.writerow(cr)
            
    # Check for exact duplicate publication names
    name_counts = defaultdict(list)
    for idx, cr in enumerate(clean_rows):
        name_counts[cr['Name']].append((idx + 2, cr)) # +2 for 1-based header row
        
    duplicates = {name: rows for name, rows in name_counts.items() if len(rows) > 1}
    
    return {
        'total_raw_rows': len(data_rows),
        'clean_rows_count': len(clean_rows),
        'dropped_missing_name': dropped_missing_name,
        'dropped_zero_or_empty_price': dropped_zero_or_empty_price,
        'missing_da_or_dr_count': len(missing_da_or_dr),
        'duplicates': duplicates,
        'clean_rows': clean_rows
    }

if __name__ == '__main__':
    res = process_file()
    print("=== DATA PROCESSING REPORT ===")
    print(f"Total raw rows in Excel: {res['total_raw_rows']}")
    print(f"Clean rows generated: {res['clean_rows_count']}")
    print(f"Dropped (Missing Name): {len(res['dropped_missing_name'])}")
    print(f"Dropped (Zero/Empty Price): {len(res['dropped_zero_or_empty_price'])}")
    for r_idx, r in res['dropped_zero_or_empty_price']:
        print(f"   -> Row {r_idx}: {r}")
    print(f"Rows with Missing DA/DR (Kept): {res['missing_da_or_dr_count']}")
    print(f"Duplicate Publication Names: {len(res['duplicates'])}")
    for name, rows in sorted(res['duplicates'].items()):
        print(f"\nPublication Name: '{name}' ({len(rows)} occurrences):")
        for row_num, cr in rows:
            print(f"  Line {row_num}: Price=${cr['Price']}, DA={cr['DA']}, DR={cr['DR']}, TAT={cr['TAT']}, Region={cr['Region']}, Sponsored={cr['Sponsored']}, DoFollow={cr['DoFollow']}, Notes='{cr['Notes']}', URL={cr['URL']}")
