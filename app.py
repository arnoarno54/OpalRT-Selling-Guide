"""
OPAL-RT Solution Finder — a guided, step-by-step sales engine.

Why a single state-driven app instead of Streamlit's ``pages/`` folder:
the path a prospect takes *depends on their previous answers*. A static set
of page files can't branch like that. Here the whole journey is one decision
graph (tree.py); this file simply reads the current node from session state and
renders it as a clean, full-screen "page". Advancing, going back and starting
over are just edits to a short history list.

Run:  streamlit run app.py
"""
from functools import lru_cache

import streamlit as st

import theme as T
import catalog
import tree

# --------------------------------------------------------------------------- #
#  Page setup + one-time CSS injection
# --------------------------------------------------------------------------- #
st.set_page_config(
    page_title="OPAL-RT Solution Finder",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)
st.markdown(T.css(), unsafe_allow_html=True)


# --------------------------------------------------------------------------- #
#  Small helpers
# --------------------------------------------------------------------------- #
def img(url: str) -> str:
    """An <img> that quietly disappears if the asset can't load, letting the
    branded gradient/dark background behind it stand in as a fallback."""
    return (f"<img src='{url}' loading='lazy' alt='' "
            f"onerror=\"this.style.display='none'\">")


@lru_cache(maxsize=None)
def depth_to_result(node_id: str) -> int:
    """Minimum number of remaining questions from this node to a result
    (the current question counts as 1). Used to drive the progress bar."""
    node = tree.NODES[node_id]
    if node["type"] == "result":
        return 0
    return 1 + min(depth_to_result(o["next"]) for o in node["options"])


def go(next_id: str, label: str) -> None:
    st.session_state.history.append(next_id)
    st.session_state.choices.append(label)
    st.rerun()


def back() -> None:
    if len(st.session_state.history) > 1:
        st.session_state.history.pop()
        st.session_state.choices.pop()
        st.rerun()


def restart() -> None:
    st.session_state.history = [tree.ROOT]
    st.session_state.choices = []
    st.rerun()


# --------------------------------------------------------------------------- #
#  Session state
# --------------------------------------------------------------------------- #
if "history" not in st.session_state:
    st.session_state.history = [tree.ROOT]
    st.session_state.choices = []

current_id = st.session_state.history[-1]
node = tree.NODES[current_id]


# --------------------------------------------------------------------------- #
#  Chrome: branded header
# --------------------------------------------------------------------------- #
st.markdown(
    f"<div class='orh'>{img(T.LOGO)}"
    f"<span class='wm'>OPAL-RT <b>Solution Finder</b></span>"
    f"<span class='tag'>Simulate · Test · Innovate</span></div>"
    f"<div class='rule'></div>",
    unsafe_allow_html=True,
)


def render_progress() -> None:
    """Progress rail + breadcrumb of the choices made so far."""
    taken = len(st.session_state.choices)
    remaining = depth_to_result(current_id)
    total = taken + remaining
    if remaining == 0:
        pct = 100
    else:
        pct = max(6, min(96, int(round(100 * taken / total)))) if total else 6

    st.markdown(
        f"<div class='prog-wrap'><div class='prog-track'>"
        f"<div class='prog-fill' style='width:{pct}%'></div></div></div>",
        unsafe_allow_html=True,
    )
    if st.session_state.choices:
        chips = "".join(
            f"<span class='crumb'><span class='n'>{i + 1}</span>{c}</span>"
            for i, c in enumerate(st.session_state.choices)
        )
        st.markdown(f"<div class='crumbs'>{chips}</div>", unsafe_allow_html=True)


def render_nav(show_back: bool) -> None:
    """Back + Start over controls."""
    st.markdown("<hr>", unsafe_allow_html=True)
    c1, c2, _ = st.columns([1, 1, 2])
    with c1:
        if show_back and st.button("← Back", type="secondary",
                                   use_container_width=True, key=f"back_{current_id}"):
            back()
    with c2:
        if st.button("↺ Start over", type="secondary",
                     use_container_width=True, key=f"reset_{current_id}"):
            restart()


# --------------------------------------------------------------------------- #
#  Question page
# --------------------------------------------------------------------------- #
def render_question(n: dict) -> None:
    render_progress()
    step = len(st.session_state.choices) + 1
    st.markdown(f"<div class='step-label'>Step {step}</div>", unsafe_allow_html=True)

    # Hero strip with the question
    st.markdown(
        f"<div class='qhero'>{img(n['image'])}"
        f"<div class='ov'><h1>{n['title']}</h1><p>{n['subtitle']}</p></div></div>",
        unsafe_allow_html=True,
    )

    # Option cards, two per row
    options = n["options"]
    cols = st.columns(2, gap="medium")
    for i, opt in enumerate(options):
        with cols[i % 2]:
            with st.container(border=True):
                st.markdown(
                    f"<div class='opt-title'>{opt['label']}</div>"
                    f"<p class='opt-desc'>{opt['desc']}</p>",
                    unsafe_allow_html=True,
                )
                if st.button("Select", key=f"opt_{current_id}_{i}",
                             type="primary", use_container_width=True):
                    go(opt["next"], opt["label"])

    render_nav(show_back=len(st.session_state.history) > 1)


# --------------------------------------------------------------------------- #
#  Result page
# --------------------------------------------------------------------------- #
def render_result(n: dict) -> None:
    render_progress()
    p = catalog.get(n["primary"])

    st.markdown("<div class='rec-eyebrow'>Recommended for you</div>",
                unsafe_allow_html=True)

    left, right = st.columns([1, 1.25], gap="large")
    with left:
        st.markdown(f"<div class='figure'>{img(p['image'])}</div>",
                    unsafe_allow_html=True)
    with right:
        highlights = "".join(f"<div class='hl'>{h}</div>" for h in p["highlights"])
        st.markdown(
            f"<span class='badge'>{p['cat']}</span>"
            f"<div class='rec-name'>{p['name']}</div>"
            f"<p class='rec-tag'>{p['tag']}</p>"
            f"<p style='color:var(--slate);font-size:.93rem;line-height:1.5;"
            f"margin:.2rem 0 .6rem'>{p['desc']}</p>"
            f"{highlights}",
            unsafe_allow_html=True,
        )

    # Why this fits
    st.markdown(
        f"<div class='why'><h4>{n['headline']}</h4><p>{n['rationale']}</p></div>",
        unsafe_allow_html=True,
    )

    # Pairs well with
    also = [a for a in n["also"] if a in catalog.PRODUCTS][:3]
    if also:
        st.markdown("<div class='section-h'>Pairs well with</div>",
                    unsafe_allow_html=True)
        cols = st.columns(len(also), gap="medium")
        for col, aid in zip(cols, also):
            ap = catalog.get(aid)
            with col:
                st.markdown(
                    f"<div class='pair-card'><div class='c'>{ap['cat']}</div>"
                    f"<div class='k'>{ap['name']}</div>"
                    f"<div class='d'>{ap['tag']}</div></div>",
                    unsafe_allow_html=True,
                )

    # Call-to-action band + buttons
    st.markdown(
        f"<div class='cta-band'>{img(T.CTA_BANNER)}"
        f"<div class='in'><h2>Ready to move forward?</h2>"
        f"<p>Talk to an OPAL-RT expert, see {p['name']} live, or get a tailored quote.</p>"
        f"</div></div>",
        unsafe_allow_html=True,
    )
    a, b = st.columns(2, gap="medium")
    with a:
        st.link_button("Buy now", T.URL_CONTACT, type="primary",
                       use_container_width=True)
    with b:
        st.link_button("Get a demo", T.URL_CONTACT, type="primary",
                       use_container_width=True)
    c, d = st.columns(2, gap="medium")
    with c:
        st.link_button("Free expert consultation", T.URL_CONTACT,
                       type="secondary", use_container_width=True)
    with d:
        st.link_button("Contact us", T.URL_CONTACT, type="secondary",
                       use_container_width=True)
    st.link_button(f"View {p['name']} on opal-rt.com  →", p["url"],
                   type="secondary", use_container_width=True)

    render_nav(show_back=True)


# --------------------------------------------------------------------------- #
#  Route
# --------------------------------------------------------------------------- #
if node["type"] == "question":
    render_question(node)
else:
    render_result(node)
