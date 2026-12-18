"""Link removal posts. Our own writing. No promises of guaranteed removal."""
from posts import post

post('how-to-deindex-a-page-from-google', 'removal',
     'Getting a Page Out of Google: Every Legitimate Route | GrokXSEO',
     'The proper ways to get a page out of Google, step by step: noindex, deletion and the Removals tool for your own site, and the routes for someone else\'s.',
     'De-indexing means Google stops showing a page in its results. How you do it depends on one question: do you control the website?',
     '''## If you own the site
You have three reliable tools.
- **Delete the page** so it returns a 404 or 410 status. Google drops it the next time it crawls the URL.
- **Add a noindex tag.** Put <meta name="robots" content="noindex"> in the page head, or send an X-Robots-Tag header. The page stays live for visitors but leaves Google after the next crawl. Do not block the page in robots.txt at the same time, or Google cannot see the tag.
- **Use the Removals tool in Search Console** to hide the URL quickly while the permanent fix takes effect. This is temporary, lasting about six months, so always pair it with deletion or noindex.

## If you do not own the site
You cannot change the page yourself, so the options are requests.
- **Ask the site owner** to remove or update the page, or to add noindex. Be polite and specific. Many publishers have a process for this.
- **Use Google's outdated content tool** once the page has changed or gone. If the page is already deleted or edited but Google still shows the old version, Google can refresh it.
- **Use Google's personal information removal** routes. Google will remove certain personal details from results, such as contact details, ID numbers, bank details and some explicit images, through its "Results about you" tools and request forms.
- **Make a legal request** where the content breaks the law, for example defamation or copyright infringement. Google has a legal removal request process.
- **Use the right to be forgotten** if you are in the EU or UK and the result is outdated, irrelevant or excessive.

## What does not work
- Fake copyright claims or fake legal threats. They can be illegal and they backfire.
- Reporting the page as spam when it is not.
- Anyone promising "guaranteed removal" without seeing the page first.

## After the page is gone from Google
Copies may live on in other search engines and archives. Check Bing too, which also supplies results to Yahoo search, and repeat the relevant requests there.

## When removal is not possible
Some pages are lawful and newsworthy, and they will stay. Then the answer is [suppression](/blog/google-removal-vs-suppression/): publishing positive, relevant content that ranks above it.''',
     [('How long does de-indexing take?', 'For your own pages, usually days to a few weeks after recrawl. For other people\'s pages it depends on their response. See our timeline post.'),
      ('Can I just block the page in robots.txt?', 'Blocking crawling does not reliably remove a page that is already indexed, and it stops Google seeing a noindex tag. Use noindex or deletion instead.')])

post('can-you-permanently-remove-a-link-from-google', 'removal',
     'Will a Removed Google Result Stay Gone? | GrokXSEO',
     'When removal from Google is permanent, when it is temporary, and why a page can come back. Plain answers before you pay anyone.',
     'Yes, sometimes. A link stays out of Google for good only when the reason it was removed stays true. Here is what that means in practice.',
     '''## Permanent removal: when the page itself is gone
If the publisher deletes the page, or adds a noindex tag and keeps it, Google drops it and will not bring it back. This is the most reliable kind of removal.

## Permanent removal: when Google removes it for a policy or legal reason
Google removes some results under its policies, for example certain personal information, or under the law, such as court-ordered removals, copyright and right-to-be-forgotten requests. These usually stick, though the same content can reappear at a new address.

## Temporary removal
The Removals tool in Search Console hides a URL for about six months. If the page is still live and indexable when that ends, it comes back. Treat it as a bridge, not a fix.

## Why removed links come back
- The publisher restores the page or republishes it at a new URL.
- Someone copies the content to another site.
- The noindex tag is removed in a site redesign.
- A temporary removal expires.

## How to keep it gone
- Get the change made at the source, not just in Google.
- Set up alerts for your name and the key phrases in the page.
- Check every few months for copies.
- Build positive content so that if something reappears it does not rank first.

## What we tell clients
We review each link before quoting. Some we can work on with a good chance of success. Some we cannot, because the content is lawful and in the public interest. We say which is which before you pay. See our [link removal service](/google-link-removal/).''',
     [('Is there a guaranteed way?', 'No honest provider can guarantee every removal. It depends on the publisher, the content and the law.')])

post('google-removal-vs-suppression', 'removal',
     'Take It Down or Push It Down? Choosing a Search Clean-up Strategy | GrokXSEO',
     'Removal takes a page out of Google. Suppression pushes it down. How to tell which one fits your situation, and why most cases use both.',
     'There are two ways to deal with a harmful search result: get rid of it, or bury it. They suit different situations and cost different amounts.',
     '''## Removal
The page is taken down at the source, or Google stops showing it.
**Best when:** the content is false, illegal, outdated, breaks platform rules or exposes private information, or the publisher is willing to help.
**Limits:** lawful, accurate news reporting is hard to remove. Requests take time and can fail.

## Suppression
You publish positive, relevant content that ranks above the bad result, pushing it off the first page.
**Best when:** the content is lawful and will stay up, or you need results quickly while removal is pursued.
**Limits:** the page still exists. Strong pages can be hard to outrank. It needs ongoing effort.

## How to choose
- **Is the content illegal, false or private?** Try removal first.
- **Is it an accurate but old news story?** Ask the publisher to update or de-index it. If they refuse, suppress.
- **Are there several bad results?** Suppression helps with all of them at once.
- **Is there a deadline,** such as a funding round or hiring push? Start suppression now and pursue removal alongside.

## What suppression involves
- Coverage in strong publications that rank well for your name.
- Well-built profiles on major platforms.
- Your own site, with pages about you and your work.
- Steady new content, so search engines keep finding fresh results.
Our [Google News packages](/google-news-indexed-package/) and [front-page programme](/fill-googles-front-page/) are built for this.

## Most cases use both
We often start suppression immediately, because it shows results within weeks, while removal requests run in the background.''',
     [('How many results do I need to push something down?', 'Page one usually shows around ten results, so you need enough strong pages to fill the places above it. The exact number depends on how strong the bad page is.')])

post('how-long-does-google-deindexing-take', 'removal',
     'From Request to Gone: Timings for Each Google Removal Route | GrokXSEO',
     'Typical timings for each route out of Google: the Removals tool, noindex, deletion, outdated content requests, legal and personal information requests.',
     'It depends on the route. Some methods work within a day, others take weeks, and requests that depend on someone else can take months.',
     '''## Fastest: the Search Console Removals tool
For pages on a site you own, a temporary removal request is often processed within a day or so. It lasts about six months, so you still need a permanent fix.

## Days to weeks: noindex or deletion on your own site
Google drops the page after it next crawls it. Popular pages are recrawled quickly. Rarely visited pages can take weeks. You can ask Google to recrawl with the URL Inspection tool.

## Days to weeks: outdated content refresh
If someone else's page has already changed or been deleted, Google's outdated content tool can update the result. Requests are often handled within days, but it varies.

## Weeks: personal information requests
Requests under Google's personal information policies are reviewed by people. Expect days to weeks, and sometimes follow-up questions.

## Weeks to months: legal and right-to-be-forgotten requests
These need careful review, and may involve back-and-forth. Some take a few weeks, others longer.

## Unpredictable: asking a publisher
The publisher may reply in a day or never. Editorial teams with a clear unpublishing policy are faster. Polite, specific requests with evidence get the best response.

## How to speed things up
- Use the right route for the situation. A wrong request just gets rejected.
- Provide evidence: screenshots, dates, court orders, proof of identity where asked.
- Follow up, but do not spam.
- Start suppression at the same time, so you see improvement while you wait.

We give a realistic timeline once we have reviewed the link. See our [removal service](/google-link-removal/).''',
     [('Why is the page still in Google after the site deleted it?', 'Google has not recrawled it yet. Use the outdated content tool to prompt an update.')])

post('does-google-remove-news-articles', 'removal',
     'An Old News Story Follows Your Name. What Can Be Done? | GrokXSEO',
     'Google rarely removes lawful news articles itself. Here is what does work: publisher updates, unpublishing requests, legal routes and suppression.',
     'People are often surprised that Google will not remove a news story just because it is unflattering. Google sees itself as an index, so it mostly leaves that decision to the publisher and the law.',
     '''## What Google will and will not do
Google generally does not remove accurate, lawful news reporting from its results because someone dislikes it. It does act where the law requires it, for example court orders, defamation findings in some places and right-to-be-forgotten decisions in the EU and UK, and where content falls under its personal information policies.

## The publisher is usually the key
Many news organisations have a policy on unpublishing or updating old stories. They may:
- **Update the article** with new facts, such as charges dropped or a case closed.
- **Anonymise it,** removing your name.
- **Add noindex,** so it stays on their site but leaves search.
- **Remove it,** usually only in serious cases.

## How to ask a publisher
- Write to the editor or the standards team, not the reporter.
- Explain what is wrong or outdated, with evidence.
- Ask for the smallest change that fixes the harm. An update or anonymisation is more likely to be accepted than deletion.
- Be patient and courteous.

## Legal routes
If the article is defamatory, breaches privacy law or a court has ordered its removal, a lawyer can make a formal request to the publisher and to Google.

## When none of that works
Lawful, accurate, newsworthy stories often stay. Then the realistic plan is suppression: building enough strong, positive results to push the story down. See [removal vs suppression](/blog/google-removal-vs-suppression/).''',
     [('Can I sue Google to remove an article?', 'Google is generally not responsible for content it indexes in many countries. Legal action normally targets the publisher. Ask a lawyer about your jurisdiction.')])

post('remove-your-name-from-google-search', 'removal',
     'Cleaning Up the Search Results for Your Name, Step by Step | GrokXSEO',
     'A practical plan for cleaning up what appears when people search your name: personal information requests, old profiles, data brokers and building better results.',
     'You cannot remove your name from Google entirely, but you can usually remove or push down the results you do not want. Work through it in this order.',
     '''## 1. Search yourself properly
Search your name in a private browser window, with and without your city, employer and middle name. Check images and news. List every result on the first two pages and mark each one keep, fix or remove.

## 2. Remove personal information
Google will remove some personal information from results, including contact details like your phone number, email and home address, ID numbers and financial details, through its "Results about you" tools and request forms. Start here. It is free and often quick.

## 3. Clean up your own accounts
- Delete or lock down old social media profiles.
- Remove old forum posts and reviews you wrote, where the site allows it.
- Update profiles you want to keep, so they show what you want seen.

## 4. Deal with people-search and data broker sites
These sites publish addresses and family details. Most have an opt-out process. It is tedious, and listings can reappear, so recheck every few months.

## 5. Ask site owners to remove or update content
For articles, posts or pages you did not write, ask the site owner politely. See [how to de-index a page](/blog/how-to-deindex-a-page-from-google/) for the routes.

## 6. Use legal routes where they apply
Defamation, harassment, copyright and right-to-be-forgotten requests in the EU and UK can remove some results. A lawyer can advise.

## 7. Build results you are happy with
What is left is best handled by giving Google better pages to show: a personal site, professional profiles and coverage in respected publications. Our [front-page programme](/fill-googles-front-page/) does this for people who want it done for them.''',
     [('Will removing results from Google remove them from the internet?', 'No. Search removal hides results, but the page may still exist. Removing it at the source is the only full fix.')])
