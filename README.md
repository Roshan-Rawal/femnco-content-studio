# Hardik Joshi · FEMNCO LinkedIn Content Studio

Static site for GitHub Pages. Prepared by Exposit Immersive Solutions.

- `data/manifest.js` — months shown, oldest first
- `data/months/YYYY-MM.js` — one file per month: posts and the FEMNCO Insights newsletter
- `data/weekly-ideas.js` — weekly ideas, newest week first
- `data/reports.js` — monthly performance reports, newest first
- `assets/YYYY-MM/` — that month's images, carousel PDFs and newsletter cover
- `config.js` — WhatsApp number and optional photo folder for "Share with Roshan"
- `build/` — scripts that render the images and write the data files

## Photo-style data posts
Data and news posts use a photo background generated with Gemini (`build/gemini_bg.py`) and the FEMNCO overlay in `build/photo_post.py` (headline with red highlight, three stat cards, source line). The API key is read from `~/.config/femnco/gemini_key` or `GEMINI_API_KEY` and is never committed.
