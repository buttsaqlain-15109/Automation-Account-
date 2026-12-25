# Leads from the booking form

- `functions/api/enquiry.js` saves each enquiry in the Cloudflare D1 database bound as `LEADS_DB`.
- `functions/leads.js` shows them at https://us.grokxseo.online/leads. Any user name works; the password is the
  Cloudflare Pages secret `LEADS_PASSWORD` (12 characters or more). Without it the page stays closed.
- `migrations/` holds the database tables. Apply with `npx wrangler d1 migrations apply LEADS_DB --remote`.
- If saving fails, the visitor still gets the WhatsApp and email options with the details filled in.
