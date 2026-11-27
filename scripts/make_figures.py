#!/usr/bin/env python3
"""Draw the report figures from the analysis outputs, never from typed numbers.

Inputs: the results files (results/<city>/, results/comparison/, results/genai/) and, for the
review-count, minimum-stay and last-review figures, the city working files in data/ (written by
the city notebooks; git-ignored).
Colours: Edinburgh #2a78d6 and Istanbul #eb6834, checked with a palette validator in light mode
(all checks passed); text in near-black and greys, with a light grid behind the data.
Output: PNG (200 dpi) and SVG files in figures/report/.
Run from the project root: python scripts/make_figures.py (any location works: paths come from
the script's own folder).
"""
import os
import textwrap
import traceback
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Project root: the folder above the one that holds this script.
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "figures", "report")
os.makedirs(OUT, exist_ok=True)
# One fixed colour per city in every figure.
CITY_COL = {"Edinburgh": "#2a78d6", "Istanbul": "#eb6834"}
# Background, primary text, secondary text, muted text and grid colours.
SURFACE, TEXT, TEXT2, MUTED, GRID = "#fcfcfb", "#0b0b0b", "#52514e", "#898781", "#e1e0d9"
# House style: one background colour, bold left-aligned titles, grey axes, frameless legends.
plt.rcParams.update({
    "figure.facecolor": SURFACE, "axes.facecolor": SURFACE, "savefig.facecolor": SURFACE,
    "font.family": "DejaVu Sans", "font.size": 10, "text.color": TEXT, "axes.labelcolor": TEXT2,
    "xtick.color": TEXT2, "ytick.color": TEXT2, "axes.edgecolor": MUTED, "axes.titlesize": 11,
    "axes.titleweight": "bold", "axes.titlelocation": "left", "legend.frameon": False,
})
# Display names for Model A's core predictors; CORE keeps their order for the forest plots.
LABELS = {"superhost": "Superhost", "host_years_z": "Host tenure (per SD)", "log_host_listings_z": "Host size, log listings (per SD)",
          "accommodates_z": "Capacity, guests (per SD)", "n_amenities_z": "Amenities (per SD)", "entire_home": "Entire home",
          "log_price_z": "Log nightly price (per SD)", "price_missing": "Price missing", "long_stay": "Long stay (30+ night minimum)"}
CORE = list(LABELS)
# Source line that ends every caption.
SOURCE = "Source: Inside Airbnb (Edinburgh 19 Sep 2026; Istanbul 25 Sep 2026); authors' calculations."


def res(city, f, **kw):
    """Read results/<city>/<f>; keyword arguments are passed to pd.read_csv."""
    return pd.read_csv(os.path.join(ROOT, "results", city.lower(), f), **kw)


def style(ax, grid_axis="y"):
    """Apply the house style: no top or right spine, a light grid on one axis behind the data."""
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis=grid_axis, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def save(fig, name, caption):
    """Add the caption below the figure, save it as PNG (200 dpi) and SVG, and close it."""
    # Caption below the lowest axis element (tick labels, axis titles, legends), wrapped to the
    # figure width, so it can never overlap the plot; bbox_inches="tight" then extends the canvas
    # to include it. Including 0.0 in the minimum keeps it below the figure's bottom edge.
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    inv = fig.transFigure.inverted()
    y0 = min([ax.get_tightbbox(r).transformed(inv).y0 for ax in fig.axes] + [0.0]) - 0.025
    # Collapse all whitespace, then wrap at about 17 characters per inch of figure width.
    wrapped = textwrap.fill(" ".join(caption.split()), width=int(fig.get_size_inches()[0] * 17))
    fig.text(0.01, y0, wrapped, fontsize=7.5, color=MUTED, ha="left", va="top")
    for ext in ("png", "svg"):
        fig.savefig(os.path.join(OUT, f"{name}.{ext}"), dpi=200, bbox_inches="tight")
    plt.close(fig)
    print("wrote", name)


def fig_language():
    """fig1_language_by_year: share of reviews written in English, by year (2015-2026), per city.

    It motivates the translation of a sample of Istanbul reviews (see the report, Section 3.4)."""
    fig, ax = plt.subplots(figsize=(7.5, 3.6))
    for c in CITY_COL:
        t = res(c, "language_by_year.csv")
        t = t[t["year"].astype(int).between(2015, 2026)]
        ax.plot(t["year"].astype(int), 100 * t["share_english"], color=CITY_COL[c], linewidth=2, marker="o", markersize=5, label=c)
        last = t.iloc[-1]   # label the end of each line with the city and its latest share
        ax.annotate(f"{c} {100 * last['share_english']:.0f}%", (int(last["year"]), 100 * last["share_english"]),
                    xytext=(6, 0), textcoords="offset points", va="center", fontsize=9, color=TEXT)
    ax.axhline(50, color=MUTED, linewidth=1, linestyle="--")
    ax.text(2015.1, 51.5, "half of reviews", fontsize=8, color=MUTED)
    ax.set_ylabel("Reviews written in English (%)"); ax.set_ylim(0, 100); ax.set_xlim(2014.6, 2027.6)
    ax.set_title("Istanbul's reviews have been mostly non-English since 2024")
    ax.legend(loc="lower left"); style(ax)
    save(fig, "fig1_language_by_year", "Language detected with py3langid on non-empty reviews. " + SOURCE)


def fig_distribution():
    """fig2_reviews_distribution: share of listings by review-count band, zero share labelled.

    Uses all listings in each city's model dataset (data/<city>/<City>_model_data.csv.gz)."""
    labels = ["0", "1-5", "6-20", "21-50", "51-100", "101-250", "250+"]
    fig, ax = plt.subplots(figsize=(7.5, 3.6))
    w = 0.38
    for i, c in enumerate(CITY_COL):
        y = pd.read_csv(os.path.join(ROOT, "data", c.lower(), f"{c}_model_data.csv.gz"), usecols=["number_of_reviews"])["number_of_reviews"]
        # Right-closed bands: (-1, 0] is exactly 0 reviews, (0, 5] is 1-5, and so on.
        share = pd.cut(y, [-1, 0, 5, 20, 50, 100, 250, np.inf], labels=labels).value_counts(normalize=True).reindex(labels) * 100
        x = np.arange(len(labels)) + (i - 0.5) * w   # Edinburgh left of each tick, Istanbul right
        ax.bar(x, share.values, width=w - 0.03, color=CITY_COL[c], label=c)
        ax.text(x[0], share.values[0] + 1, f"{share.values[0]:.0f}%", ha="center", fontsize=8.5, color=TEXT)
    ax.set_xticks(np.arange(len(labels)), labels); ax.set_xlabel("Number of reviews per listing")
    ax.set_ylabel("Share of listings (%)"); ax.legend()
    ax.set_title("A third of Istanbul listings have never been reviewed")
    style(ax); save(fig, "fig2_reviews_distribution", SOURCE)


def fig_min_nights():
    """fig3_minimum_nights: listings and never-reviewed shares by minimum-stay band, all listings.

    It shows Istanbul's bunching at exactly 100 nights, the permit threshold in Law 7464."""
    # Right-closed bands: (0, 2] = 1-2 nights, ..., (99, 100] = exactly 100, (100, 10000] = 101+.
    bands = [0, 2, 6, 29, 99, 100, 10_000]
    blabels = ["1-2", "3-6", "7-29", "30-99", "exactly 100", "101+"]
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.8))
    for i, c in enumerate(CITY_COL):
        d = pd.read_csv(os.path.join(ROOT, "data", c.lower(), f"{c}_features.csv.gz"), usecols=["minimum_nights", "number_of_reviews"])
        d["band"] = pd.cut(d["minimum_nights"], bands, labels=blabels)
        share = d["band"].value_counts(normalize=True).reindex(blabels) * 100
        # Never-reviewed share per band, hidden (NaN) where the band has fewer than 30 listings.
        zero = d.groupby("band", observed=False)["number_of_reviews"].apply(lambda s: 100 * (s == 0).mean() if len(s) >= 30 else np.nan).reindex(blabels)
        x = np.arange(len(blabels)) + (i - 0.5) * 0.38
        axes[0].bar(x, share.values, width=0.35, color=CITY_COL[c], label=c)
        axes[1].bar(x, zero.values, width=0.35, color=CITY_COL[c], label=c)
        if c == "Istanbul":   # label Istanbul's "exactly 100" bars (band index 4)
            axes[0].text(x[4], share.values[4] + 1.5, f"{share.values[4]:.0f}%", ha="center", fontsize=8.5)
            axes[1].text(x[4], zero.values[4] + 1.5, f"{zero.values[4]:.0f}%", ha="center", fontsize=8.5)
    for ax, t, yl in [(axes[0], "Share of listings by minimum stay", "Share of listings (%)"),
                      (axes[1], "Listings never reviewed, by minimum stay", "Never reviewed (%)")]:
        ax.set_xticks(np.arange(len(blabels)), blabels, fontsize=8.5); ax.set_xlabel("Minimum nights")
        ax.set_ylabel(yl); ax.set_title(t); style(ax)
    axes[0].legend()
    fig.suptitle("Istanbul: one listing in three sets a 100-night minimum stay (Law 7464: permits for lets of up to 100 days)",
                 x=0.01, ha="left", fontsize=10.5, fontweight="bold")
    fig.tight_layout(rect=(0, 0.03, 1, 0.93))
    save(fig, "fig3_minimum_nights", "Bars hidden where a band has fewer than 30 listings. " + SOURCE)


def fig_predicted():
    """fig4_predicted_counts: observed vs Poisson- and NB-predicted shares by number of reviews.

    Read from model_a_predicted_counts.csv (pre-registered all-listings Model A); it shows how
    well each model reproduces the never-reviewed share."""
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.6), sharey=False)
    for ax, c in zip(axes, CITY_COL):
        t = res(c, "model_a_predicted_counts.csv")
        ax.bar(t["reviews"], 100 * t["observed"], color="#d8d6ce", width=0.8, label="Observed")
        ax.plot(t["reviews"], 100 * t["poisson"], color=TEXT2, linewidth=2, marker="o", markersize=4, linestyle="--", label="Poisson")
        ax.plot(t["reviews"], 100 * t["negative_binomial"], color=CITY_COL[c], linewidth=2, marker="s", markersize=4, label="Negative Binomial")
        ax.set_title(f"{c}: observed vs predicted"); ax.set_xlabel("Number of reviews"); ax.set_ylabel("Share of listings (%)")
        ax.legend(fontsize=8.5); style(ax)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    save(fig, "fig4_predicted_counts", "Model A, all listings, SEs clustered by host. " + SOURCE)


def forest(ax, tables, col, title, xlabel, vars_=None):
    """Forest plot on `ax`: each city's estimates with 95% CIs, on a log x axis with a line at 1.

    `tables` maps city -> results table with columns `col` (IRR or OR), ci_low and ci_high;
    `vars_` sets the predictors and their order (default: CORE)."""
    vars_ = vars_ or CORE
    n = len(vars_)
    for i, (c, t) in enumerate(tables.items()):
        y = np.arange(n) + (i - 0.5) * 0.32   # offset the two cities around each row
        v = t.reindex(vars_)
        # Asymmetric error bars: distance from the estimate to each CI bound.
        ax.errorbar(v[col], y, xerr=[v[col] - v["ci_low"], v["ci_high"] - v[col]], fmt="o", color=CITY_COL[c],
                    markersize=6, elinewidth=2, capsize=0, label=c)
    ax.axvline(1, color=MUTED, linewidth=1)   # 1 = no association
    ax.set_xscale("log"); ax.set_yticks(np.arange(n), [LABELS[v] for v in vars_])
    if not ax.yaxis_inverted():   # shared y axes (fig6) must be inverted once, not once per panel
        ax.invert_yaxis()
    ax.set_xlabel(xlabel); ax.set_title(title); style(ax, "x")
    # Ticks: the round values from a fixed list that fall inside the CI range (with a margin).
    lo = min(t.reindex(vars_)["ci_low"].min() for t in tables.values()); hi = max(t.reindex(vars_)["ci_high"].max() for t in tables.values())
    ticks = [x for x in [0.02, 0.05, 0.1, 0.2, 0.5, 1, 2, 5, 10, 20] if lo * 0.8 <= x <= hi * 1.25]
    ax.xaxis.set_major_locator(matplotlib.ticker.FixedLocator(ticks))
    ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda x, _: f"{x:g}"))
    ax.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())


def fig_model_a():
    """fig5_model_a_irr: Model A IRRs with 95% CIs for both cities, short-term listings.

    long_stay is left out: the short-term sample contains no long-stay listings."""
    fig, ax = plt.subplots(figsize=(7.5, 4.6))
    forest(ax, {c: res(c, "model_a_st_irr.csv", index_col=0) for c in CITY_COL}, "IRR",
           "Model A: what goes with more reviews (short-term listings)", "Incidence rate ratio (log scale; 1 = no difference)", [v for v in CORE if v != "long_stay"])
    # Legend outside the plot, so it never covers a marker.
    ax.legend(loc="upper left", bbox_to_anchor=(1.01, 1.0), frameon=False)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    save(fig, "fig5_model_a_irr", "Negative Binomial on listings with a minimum stay under 30 nights, 95% CIs, SEs clustered by host. " + SOURCE)


def fig_hurdle():
    """fig6_hurdle: the hurdle model on short-term listings, Part 1 beside Part 2.

    Left: odds ratios for getting a first review. Right: IRRs for the count among reviewed
    listings. The panels share the predictor axis but measure different things."""
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.6), sharey=True)
    forest(axes[0], {c: res(c, "hurdle_part1_st_logit_or.csv", index_col=0) for c in CITY_COL}, "OR",
           "Part 1: getting a first review", "Odds ratio (log scale)", [v for v in CORE if v != "long_stay"])
    forest(axes[1], {c: res(c, "hurdle_part2_st_ztnb_irr.csv", index_col=0) for c in CITY_COL}, "IRR",
           "Part 2: how many reviews (reviewed listings)", "Incidence rate ratio (log scale)", [v for v in CORE if v != "long_stay"])
    # Legend bottom right, which is empty; upper right covered the superhost markers.
    axes[1].legend(loc="lower right")
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    save(fig, "fig6_hurdle", "Hurdle model on short-term listings: logit (Part 1) and zero-truncated Negative Binomial (Part 2), SEs clustered by host. " + SOURCE)


def fig_replication():
    """fig7_replication_matrix: the replication matrix as a grid of coloured verdict cells.

    Rows are predictors, columns are city-by-benchmark comparisons from replication_matrix.csv;
    rows in which every comparison is "not comparable" or empty are dropped."""
    rm = pd.read_csv(os.path.join(ROOT, "results", "comparison", "replication_matrix.csv"))
    # Istanbul is compared with both Sengupta et al. regions on the same specification (their
    # H-NB against our reviewed-only estimates).
    cols = ["Edinburgh vs Sengupta Europe NB", "Edinburgh vs Sengupta Europe H-NB", "Edinburgh vs Biswas London",
            "Istanbul vs Sengupta Europe H-NB", "Istanbul vs Sengupta Asia-Pacific H-NB", "Istanbul vs Biswas London"]
    heads = ["Edinburgh vs\nSengupta Europe\n(NB)", "Edinburgh vs\nSengupta Europe\n(H-NB)", "Edinburgh vs\nBiswas London",
             "Istanbul vs\nSengupta Europe\n(H-NB)", "Istanbul vs\nSengupta Asia-Pac.\n(H-NB)", "Istanbul vs\nBiswas London"]
    # Drop predictors with no comparable benchmark in any column.
    rm = rm[rm[cols].apply(lambda r: not all(str(v) in ("not comparable", "nan") for v in r), axis=1)].reset_index(drop=True)
    # Display names for the row labels.
    nice = {**LABELS, "price_vs_area (signed)": "Price vs neighbourhood (signed)", "price_vs_area (absolute)": "Price vs neighbourhood (absolute)",
            "log_desc_words_z": "Description length", "desc_pos_z": "Description positive tone", "desc_neg_z": "Description negative tone",
            "desc_lix_z": "Readability (LIX)", "promo_rate_z": "Promotional words", "profile_pic": "Host profile photo",
            "identity_verified": "Host identity verified", "review_scores_rating_z": "Overall rating", "review_scores_cleanliness_z": "Cleanliness rating",
            "review_scores_communication_z": "Communication rating", "share_positive_z": "Share of positive reviews",
            "review_neg_z": "Review negativity (VADER)", "host response time": "Host response time", "instant booking": "Instant booking"}
    # Diverging green-purple (the PRGn poles from ColorBrewer, both passing a check for colour
    # vision deficiency); lighter steps = weaker evidence. Every cell also shows its verdict as
    # text, so colour is never the only cue.
    colour = {"replicates": "#1b7837", "replicates (weak)": "#a6dba0", "replicates (1 spec.)": "#a6dba0", "same sign, n.s.": "#d9d9d9", "opposite sign": "#762a83", "opposite sign, n.s.": "#c2a5cf",
              "paper n.s.": "#e7e5de", "not comparable": "#f4f3ef"}
    fig, ax = plt.subplots(figsize=(12, 0.38 * len(rm) + 1.8))   # height grows with the rows
    for i in range(len(rm)):
        for j, col in enumerate(cols):
            v = str(rm.iloc[i][col])
            # Map long verdicts to a short key: not testable, ambiguous, not comparable.
            key = ("not testable" if v.startswith("not testable") else "ambiguous" if v.startswith("ambiguous")
                   else "not comparable" if v.startswith("not comparable") else v)
            fill = colour.get(key, "#ffffff")   # white where no colour is set
            ax.add_patch(plt.Rectangle((j, i), 0.96, 0.9, color=fill, ec=GRID))
            # Cell text: the verdict, shortened for the long ones; empty for a missing value.
            label = {"not testable": "not testable", "ambiguous": "ambiguous coding", "nan": "",
                     "not comparable": "not comparable" + ("\n(bedrooms)" if "bedrooms" in v else "")}.get(key, v)
            # White text on the two darkest fills.
            ax.text(j + 0.48, i + 0.45, label, ha="center", va="center", fontsize=7.2,
                    color="#ffffff" if key in ("replicates", "opposite sign") else TEXT)
    ax.set_xlim(0, len(cols)); ax.set_ylim(len(rm), 0)
    ax.set_xticks(np.arange(len(cols)) + 0.48, heads, fontsize=8)
    # [PH]: guest-side rows whose verdicts come from the post hoc revised Model B specifications.
    post_hoc = {"review_scores_rating_z", "review_scores_cleanliness_z", "review_scores_communication_z", "share_positive_z", "review_neg_z"}
    ax.set_yticks(np.arange(len(rm)) + 0.45, [nice.get(v, v) + (" [PH]" if v in post_hoc else "") for v in rm["variable"]], fontsize=8)
    ax.tick_params(length=0); ax.spines[:].set_visible(False)
    ax.set_title("Do the published predictors hold? Sign and significance against Biswas et al. (2020) and Sengupta et al. (2021)", fontsize=10)
    fig.tight_layout(rect=(0, 0.02, 1, 1))
    save(fig, "fig7_replication_matrix", "Replicates = the paper's estimate is significant at its own threshold (Sengupta et al.: * p < 0.05; Biswas et al.: * p < 0.1) and ours has the same sign with p < 0.05 (short-term listings).\n"
         "Sengupta NB vs our one-part NB; Sengupta H-NB (read as the count part of their hurdle model; their table prints one H-NB column) and Biswas (no zero-review listings) vs our reviewed-only estimates; Istanbul is compared with both regions on H-NB. Capacity is not compared with Biswas et al., who used bedrooms. Guest ratings and review sentiment: verdict from\n"
         "the four revised Model B specifications (significant in at least 3 of 4); the overall rating enters one specification only (\"1 spec.\"). [PH] = post hoc revised specification (the pre-registered Model B gives different verdicts). Weak = 0.01 ≤ p < 0.05. Benchmarks: the papers' published tables. " + SOURCE)


def fig_law_timing():
    """fig9_istanbul_last_review_timing: when reviewed Istanbul listings got their latest review.

    Quarter of the latest review, from 2020, for exactly-100-night minimums vs minimums under 30
    nights, with Law 7464's start (1 Jan 2024) marked. Descriptive, not causal."""
    # Istanbul listing-level file (reviews aggregated per listing, left-joined to the listings).
    d = pd.read_csv(os.path.join(ROOT, "data", "istanbul", "Istanbul_listing_level.csv.gz"), usecols=["minimum_nights", "last_review"], low_memory=False)
    d = d.dropna(subset=["last_review"])   # reviewed listings only
    # "half" holds the start date of the quarter of each listing's latest review.
    d["half"] = pd.to_datetime(d["last_review"]).dt.to_period("Q").dt.start_time
    d["group"] = np.where(d["minimum_nights"] == 100, "Exactly 100-night minimum", "Minimum under 30 nights")
    # Keep only the two groups compared.
    d = d[(d["minimum_nights"] == 100) | (d["minimum_nights"] < 30)]
    fig, ax = plt.subplots(figsize=(8.5, 3.6))
    for g, col in [("Minimum under 30 nights", CITY_COL["Edinburgh"]), ("Exactly 100-night minimum", CITY_COL["Istanbul"])]:
        # Share of the group's listings whose latest review falls in each quarter (computed over
        # all quarters, plotted from 2020).
        s = d[d["group"] == g]["half"].value_counts(normalize=True).sort_index() * 100
        s = s[s.index >= pd.Timestamp("2020-01-01")]
        ax.plot(s.index, s.values, color=col, linewidth=2, marker="o", markersize=4, label=g)
    ax.axvline(pd.Timestamp("2024-01-01"), color=MUTED, linestyle="--", linewidth=1)
    ax.text(pd.Timestamp("2024-01-20"), ax.get_ylim()[1] * 0.92, "Law 7464 in force (1 Jan 2024)", fontsize=8, color=TEXT2)
    ax.set_ylabel("Share of the group's reviewed listings (%)"); ax.set_xlabel("Quarter of the listing's most recent review")
    ax.set_title("Istanbul: the 100-night listings stopped collecting reviews around 2024")
    ax.legend(loc="upper left"); style(ax)
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    save(fig, "fig9_istanbul_last_review_timing", "Reviewed Istanbul listings only; descriptive, not causal. " + SOURCE)


def fig_complaints():
    """fig8_complaints_vs_vader: GenAI-flagged problem reviews vs reviews VADER calls not positive.

    300 reviews per city, from results/genai/complaints_summary.csv. The caption adds how many
    flagged reviews VADER scores positive and the mean human-GenAI kappa for complaints."""
    f = os.path.join(ROOT, "results", "genai", "complaints_summary.csv")
    cs = pd.read_csv(f)
    fig, ax = plt.subplots(figsize=(7.5, 3.4))
    w = 0.38
    for i, r in cs.iterrows():
        # Two groups of bars (GenAI problems, VADER not positive), one bar per city in each.
        x = np.array([0, 1]) + (i - 0.5) * w
        vals = [r["ai_problems"], r["vader_not_positive"]]
        ax.bar(x, vals, width=w - 0.03, color=CITY_COL[r["city"]], label=r["city"])
        for xx, vv in zip(x, vals):
            ax.text(xx, vv + 1, f"{int(vv)}", ha="center", fontsize=9)
    ax.set_xticks([0, 1], ["Reviews with a concrete problem\n(GenAI coding)", "Reviews VADER does not score positive\n(compound < 0.05)"])
    ax.set_ylabel("Reviews (of 300 per city)"); ax.legend()
    # Title range: GenAI-flagged problems / VADER "not positive" reviews, per city.
    ratios = (cs["ai_problems"] / cs["vader_not_positive"]).round(1)
    ax.set_title(f"The AI coder flags {ratios.min():g} to {ratios.max():g} times as many problem reviews as VADER")
    # Caption: flagged reviews that VADER nevertheless scores positive, per city.
    inside = "; ".join(f"{r['city']} {int(r['ai_problems_vader_positive'])} of {int(r['ai_problems'])}" for _, r in cs.iterrows())
    # Mean of the two human-GenAI kappas for the complaint code, per city (from agreement.csv).
    ag = pd.read_csv(os.path.join(ROOT, "results", "genai", "agreement.csv"))
    kap = " and ".join(f"{ag[(ag.city == c) & (ag.variable == 'complaint')]['kappa_human_ai_mean'].iloc[0]:.2f}" for c in cs["city"])
    style(ax); save(fig, "fig8_complaints_vs_vader", f"AI-flagged reviews that VADER scores as positive: {inside}. "
                    f"GenAI coding: LLM coder, blind, 26 Nov 2026 (Appendix D); checked against two human coders per city (complaint kappa {kap}). " + SOURCE)


if __name__ == "__main__":
    # Draw each figure in turn; a failure prints its traceback and the other figures still run.
    for f in [fig_language, fig_distribution, fig_min_nights, fig_predicted, fig_model_a, fig_hurdle, fig_replication, fig_complaints, fig_law_timing]:
        try:
            f()
        except Exception:
            print(f"FAILED {f.__name__}:"); traceback.print_exc()
