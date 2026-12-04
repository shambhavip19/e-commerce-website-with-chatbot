# Morrow & Muse (demo home-decor store, fictional, not for sale) 

https://morrow-and-muse-storefront.onrender.com/

Backend: `cd services/api && pip install -r requirements.txt && uvicorn main:app --reload`  (set ANTHROPIC_API_KEY for LLM intent/replies; works without it via rule-based fallback)
Frontend: `cd apps/storefront && npm i && npm run dev`  (proxies /api to :8000)
Catalogue: `python data/gen.py` regenerates 64 products + SVG images. Replace `images` in services/api/data/catalogue.json with real photos.
Deploy: frontend -> Vercel/Netlify (set a rewrite of /api to the API URL), API -> Render/Fly.
Muse is isolated in apps/storefront/src/components/Muse.tsx and talks only to POST /api/chat.

## v2 additions
Muse Studio (/studio, POST /api/room, GET /api/alternatives), moodboards (/moodboards, stored in browser localStorage), style quiz (/quiz), collections/looks/complete-the-look endpoints. Colour token names in tailwind.config.js are unchanged and map to: cocoa=deep brown, powder=powder blue, gold=golden, cream=ivory.
Re-run `python data/gen.py` after pulling this version (adds furniture + new palette).
