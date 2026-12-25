CREATE TABLE leads (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  request_id TEXT NOT NULL UNIQUE,
  reference TEXT NOT NULL,
  created_at INTEGER NOT NULL,
  goal TEXT NOT NULL DEFAULT '',
  publications TEXT NOT NULL DEFAULT '',
  timeline TEXT NOT NULL DEFAULT '',
  name TEXT NOT NULL,
  email TEXT NOT NULL,
  company TEXT NOT NULL DEFAULT '',
  phone TEXT NOT NULL DEFAULT '',
  country TEXT NOT NULL DEFAULT '',
  status TEXT NOT NULL DEFAULT 'new'
);

-- Recent attempts per visitor, used only to stop floods. Rows older than a day are removed.
CREATE TABLE attempts (
  bucket TEXT NOT NULL,
  created_at INTEGER NOT NULL
);
CREATE INDEX attempts_bucket ON attempts (bucket, created_at);
