# SharkPool public API mini dashboard

Single-page app that reads **SharkLabs / SharkPool** data from `https://public-api.sharkpool.org` ([docs](https://public-api.sharkpool.org/docs)).

The upstream API does not send permissive CORS headers, so this repo includes **same-origin `/api` proxies** for Vercel and Netlify. The page tries `/api/...` first when served over HTTP(S), then falls back to the public origin.

## Fastest way to submit

1. Create a new GitHub repository and push this folder.
2. On [Vercel](https://vercel.com): New Project → Import that repo → Deploy (defaults are fine). You get a live HTTPS URL for the quest form.
3. Optional: if the repo is private, invite `sharksolnode@gmail.com` per quest instructions.

## Local terminal check (no deploy)

```bash
python demo.py
```

## License

MIT (or replace with your preference).
