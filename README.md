# OPAL-RT Solution Finder

A guided, step-by-step **sales engine** built with Streamlit. A prospect answers
a few questions — starting from *what they're trying to do* — and the app drills
down to a specific OPAL-RT product or service, complete with a "why this fits"
explanation, complementary products, and call-to-action buttons (Buy now, Get a
demo, Free expert consultation, Contact us).

---

## Quickstart (run locally)

You need **Python 3.9+**.

```bash
# 1. (optional) create a virtual environment
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate

# 2. install dependencies
pip install -r requirements.txt

# 3. run
streamlit run app.py
```

Streamlit opens the app at `http://localhost:8501`.

> Health check: `python tree.py` prints a one-line report confirming every
> question links to a real node and every product is reachable. Run it after any
> edit to the tree or catalog.

---

## Deploy on GitHub + Streamlit Community Cloud (free)

1. **Push to GitHub.** Create a repo and push all the files in this folder
   (keep the structure below — the `.streamlit/` folder matters).

   ```bash
   git init
   git add .
   git commit -m "OPAL-RT Solution Finder"
   git branch -M main
   git remote add origin https://github.com/<you>/opalrt-solution-finder.git
   git push -u origin main
   ```

2. **Deploy.** Go to <https://share.streamlit.io>, sign in with GitHub, click
   **Create app → Deploy a public app from GitHub**, then choose:
   - Repository: `<you>/opalrt-solution-finder`
   - Branch: `main`
   - Main file path: `app.py`

   Click **Deploy**. First build takes a minute or two; afterwards every
   `git push` to `main` redeploys automatically.

3. **Share** the resulting `https://<app-name>.streamlit.app` URL.

That's the easiest path. The same repo also runs on any host that can do
`pip install -r requirements.txt` and `streamlit run app.py` (Azure App Service,
a container, an internal VM, etc.).

---

## Project structure

```
opalrt-solution-finder/
├── app.py                # routing + page rendering (the wizard)
├── tree.py               # the decision tree (questions + result leaves)
├── catalog.py            # the product/service catalog
├── theme.py              # brand colors, image URLs, and all CSS
├── requirements.txt
├── README.md
├── .streamlit/
│   └── config.toml       # base theme (brand colors before CSS loads)
└── assets/               # optional local image fallbacks (see below)
```

**Separation of concerns** keeps it easy to maintain:
`catalog.py` = *what* you sell, `tree.py` = *how prospects find it*,
`theme.py` = *how it looks*, `app.py` = the engine that ties them together.

---

## How to customize

### Edit a product or service
Open **`catalog.py`** and change the relevant entry in `PRODUCTS`. Each entry
has `name`, `cat` (the badge), `tag` (one-liner), `desc`, up to four
`highlights`, an `image`, and the canonical `url` used by *View product*. Add a
brand-new offering by adding a new entry with a unique id.

### Change the questions or the path
Open **`tree.py`**.
- A **question** is an entry in `QUESTIONS` with a `title`, `subtitle`, hero
  `image`, and a list of `options`. Each option has a `label`, a short `desc`,
  and `next` — the id of the node it leads to.
- A **result** is one compact line in `RESULTS`:
  `id: (primary, [also...], headline, rationale)`. `primary` is the headline
  recommendation; `also` are the "pairs well with" cards.

To add a recommendation, add a result to `RESULTS` and point some option's
`next` at it. To add a step, add a question to `QUESTIONS` and re-point the
options around it. Run `python tree.py` to confirm everything still links up.

### Rebrand the colors
All brand decisions live at the top of **`theme.py`**. Change `RED` to your
exact brand hex and the whole app re-skins. If you have the official OPAL-RT
brand kit, paste the precise Pantone/HEX into `RED` (and update `primaryColor`
in `.streamlit/config.toml` to match).

---

## A note on the product images

The product and category graphics load **directly from opal-rt.com's CDN** (the
exact URLs are in `theme.py`). This keeps the repo light and always in sync with
the live site. Two practical notes:

- Images load **in the browser**, not on the server. If a future hotlink-
  protection rule on opal-rt.com ever blocks external embedding, any image that
  fails simply hides itself and the branded dark/gradient panel behind it shows
  instead — the layout never breaks.
- **Want fully self-hosted images?** Drop local copies into `assets/` and swap
  the URL constants in `theme.py` for `assets/<file>.png`. Streamlit serves
  files referenced relatively, so no other change is needed.

---

## How the recommendations are organized (the short version)

The tree is **objective-first**, not product-type-first. The website's own
navigation is organized by product type — ideal once you know the catalog — but
a prospect usually knows their *problem*, not the product name. So the first
question asks what they're trying to do, and the very next branch asks **how
they want to test** (HIL / RCP / SIL / PHIL), because that single choice carries
the most information: it sets the whole system architecture and cuts across
every product line. From there the tree narrows by **domain → fidelity/solver →
scale → specific product**. Anyone who *does* know the catalog can take the
"Browse by product type" path instead. Every product in `catalog.py` is the
headline recommendation of at least one result, so nothing is orphaned.
