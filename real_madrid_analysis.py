"""
Real Madrid Performance Analysis: 2022-23 to 2024-25
=====================================================
A data analysis project comparing Real Madrid's last three La Liga seasons,
focusing on results, goals, injuries, and key player contributions.
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
import os

OUTPUT_DIR = "output"
os.makedirs(OUTPUT_DIR, exist_ok=True)

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["axes.spines.top"] = False
plt.rcParams["axes.spines.right"] = False

COLORS = {
    "gold":    "#F5C518",
    "white":   "#FFFFFF",
    "dark":    "#1A1A2E",
    "blue":    "#378ADD",
    "red":     "#E24B4A",
    "green":   "#3B6D11",
    "gray":    "#888780",
    "amber":   "#EF9F27",
    "bg":      "#F7F7F5",
}

# ── 1. SEASON RESULTS ─────────────────────────────────────────────────────────

seasons_df = pd.DataFrame({
    "Season":  ["2022-23", "2023-24", "2024-25"],
    "Played":  [38, 38, 38],
    "Won":     [24, 29, 26],
    "Drawn":   [6,  8,  6],
    "Lost":    [8,  1,  6],
    "GF":      [75, 87, 76],
    "GA":      [36, 26, 47],
    "Points":  [78, 95, 84],
    "Position":[2,  1,  2],
    "Title":   [False, True, False],
})
seasons_df["GD"] = seasons_df["GF"] - seasons_df["GA"]
seasons_df["Win%"] = (seasons_df["Won"] / seasons_df["Played"] * 100).round(1)

# ── 2. INJURY DATA ────────────────────────────────────────────────────────────

injuries_df = pd.DataFrame({
    "Season":   ["2022-23", "2023-24", "2024-25"],
    "Total":    [28, 34, 51],
    "Defense":  [8,  12, 22],
    "Midfield": [10, 12, 15],
    "Attack":   [7,  7,  10],
    "GK":       [3,  3,  4],
})

# Major long-term injuries
major_injuries = pd.DataFrame({
    "Player":   ["Alaba",    "Courtois", "Militao",  "Carvajal", "Militao",  "Alaba",    "Carvajal"],
    "Season":   ["2023-24",  "2023-24",  "2023-24",  "2024-25",  "2024-25",  "2024-25",  "2024-25"],
    "Type":     ["ACL",      "ACL",      "ACL",      "ACL",      "ACL",      "ACL",      "ACL"],
    "Months":   [8,          11,         9,          8,          7,          6,          7],
    "Position": ["DEF",      "GK",       "DEF",      "DEF",      "DEF",      "DEF",      "DEF"],
})

# ── 3. GOAL SCORERS ───────────────────────────────────────────────────────────

scorers_df = pd.DataFrame({
    "Player":      ["Benzema", "Vinicius", "Rodrygo", "Bellingham",
                    "Vinicius", "Bellingham", "Rodrygo", "Joselu",
                    "Mbappe",  "Vinicius",  "Bellingham", "Rodrygo"],
    "Season":      ["2022-23"]*4 + ["2023-24"]*4 + ["2024-25"]*4,
    "Goals":       [19, 17, 10, 0,
                    11, 23, 11, 9,
                    31, 15, 5,  7],
})

# ── 4. El CLASICO RECORD ──────────────────────────────────────────────────────

clasico_df = pd.DataFrame({
    "Date":      ["Oct 2022", "Mar 2023", "Apr 2024", "Oct 2024", "Jan 2025", "Apr 2025"],
    "Venue":     ["Away", "Home", "Home", "Home", "Neutral", "Neutral"],
    "RM_Goals":  [3, 2, 3, 0, 2, 1],
    "Barca_Goals":[1, 1, 2, 4, 5, 3],
    "Result":    ["W","W","W","L","L","L"],
    "Season":    ["2022-23","2022-23","2023-24","2024-25","2024-25","2024-25"],
})

# ── 5. TACTICAL FORMATIONS ────────────────────────────────────────────────────

tactics_df = pd.DataFrame({
    "Season":           ["2022-23", "2023-24", "2024-25"],
    "Primary":          ["4-3-3",   "4-3-3",   "4-4-2"],
    "Avg_Possession":   [53.1,      56.2,      51.8],
    "Shots_per_game":   [14.2,      16.1,      13.9],
    "xG_per_game":      [1.72,      2.01,      1.68],
    "xGA_per_game":     [1.18,      0.89,      1.17],
    "Pressing_PPDA":    [10.2,      9.8,       12.4],
})

print("✅ All datasets created successfully.")
print(f"\nSeasons summary:\n{seasons_df[['Season','Won','Lost','Points','GF','GA','Position']].to_string(index=False)}")


# ═══════════════════════════════════════════════════════════════════════════════
#  FIGURE 1 — Season Overview Dashboard
# ═══════════════════════════════════════════════════════════════════════════════

fig, axes = plt.subplots(2, 3, figsize=(16, 10))
fig.patch.set_facecolor(COLORS["bg"])
fig.suptitle("Real Madrid — La Liga Performance Analysis (2022–2025)",
             fontsize=17, fontweight="bold", y=0.98, color=COLORS["dark"])

ax = axes[0, 0]
ax.set_facecolor(COLORS["bg"])
x = np.arange(len(seasons_df["Season"]))
width = 0.25
ax.bar(x - width, seasons_df["Won"],   width, label="Won",   color=COLORS["green"], alpha=0.9)
ax.bar(x,         seasons_df["Drawn"], width, label="Drawn",  color=COLORS["amber"], alpha=0.9)
ax.bar(x + width, seasons_df["Lost"],  width, label="Lost",   color=COLORS["red"],   alpha=0.9)
ax.set_xticks(x); ax.set_xticklabels(seasons_df["Season"])
ax.set_title("Results Breakdown", fontweight="bold", color=COLORS["dark"])
ax.set_ylabel("Matches")
ax.legend(fontsize=9)
ax.set_ylim(0, 35)
for bar in ax.patches:
    h = bar.get_height()
    if h > 0:
        ax.text(bar.get_x() + bar.get_width()/2, h + 0.3, str(int(h)),
                ha="center", va="bottom", fontsize=8, color=COLORS["dark"])

ax = axes[0, 1]
ax.set_facecolor(COLORS["bg"])
ax.plot(seasons_df["Season"], seasons_df["GF"], "o-", color=COLORS["green"],
        linewidth=2.5, markersize=8, label="Goals For")
ax.plot(seasons_df["Season"], seasons_df["GA"], "s--", color=COLORS["red"],
        linewidth=2.5, markersize=8, label="Goals Against")
ax.fill_between(seasons_df["Season"], seasons_df["GF"], seasons_df["GA"],
                alpha=0.08, color=COLORS["blue"])
for i, (gf, ga, s) in enumerate(zip(seasons_df["GF"], seasons_df["GA"], seasons_df["Season"])):
    ax.annotate(str(gf), (s, gf), textcoords="offset points", xytext=(0, 8),
                ha="center", fontsize=9, color=COLORS["green"], fontweight="bold")
    ax.annotate(str(ga), (s, ga), textcoords="offset points", xytext=(0, -14),
                ha="center", fontsize=9, color=COLORS["red"], fontweight="bold")
ax.set_title("Goals For vs Against", fontweight="bold", color=COLORS["dark"])
ax.set_ylabel("Goals")
ax.legend(fontsize=9)

ax = axes[0, 2]
ax.set_facecolor(COLORS["bg"])
bar_colors = [COLORS["gold"] if t else COLORS["gray"] for t in seasons_df["Title"]]
bars = ax.bar(seasons_df["Season"], seasons_df["Points"], color=bar_colors, alpha=0.9, width=0.5)
ax.set_title("Points per Season", fontweight="bold", color=COLORS["dark"])
ax.set_ylabel("Points")
ax.set_ylim(60, 105)
for bar, pts in zip(bars, seasons_df["Points"]):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
            str(pts), ha="center", va="bottom", fontsize=12, fontweight="bold", color=COLORS["dark"])
gold_patch = mpatches.Patch(color=COLORS["gold"], label="La Liga Champion")
gray_patch = mpatches.Patch(color=COLORS["gray"], label="Runner-up")
ax.legend(handles=[gold_patch, gray_patch], fontsize=9)

ax = axes[1, 0]
ax.set_facecolor(COLORS["bg"])
bar_colors_i = [COLORS["green"], COLORS["amber"], COLORS["red"]]
bars = ax.bar(injuries_df["Season"], injuries_df["Total"], color=bar_colors_i, alpha=0.9, width=0.5)
ax.set_title("Total Injuries per Season", fontweight="bold", color=COLORS["dark"])
ax.set_ylabel("Number of Injuries")
for bar, val in zip(bars, injuries_df["Total"]):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
            str(val), ha="center", va="bottom", fontsize=12, fontweight="bold", color=COLORS["dark"])

ax = axes[1, 1]
ax.set_facecolor(COLORS["bg"])
positions = ["Defense", "Midfield", "Attack", "GK"]
pos_colors = [COLORS["red"], COLORS["blue"], COLORS["green"], COLORS["amber"]]
x = np.arange(len(positions))
for i, (season, row) in enumerate(injuries_df.iterrows()):
    vals = [row["Defense"], row["Midfield"], row["Attack"], row["GK"]]
    ax.plot(x, vals, "o-", label=injuries_df["Season"].iloc[i],
            linewidth=2, markersize=7, alpha=0.85)
ax.set_xticks(x); ax.set_xticklabels(positions)
ax.set_title("Injuries by Position", fontweight="bold", color=COLORS["dark"])
ax.set_ylabel("Injuries")
ax.legend(fontsize=9)

ax = axes[1, 2]
ax.set_facecolor(COLORS["bg"])
tactics_df_plot = tactics_df.copy()
x = np.arange(len(tactics_df_plot))
ax.bar(x - 0.2, tactics_df_plot["xG_per_game"],  0.4, label="xG (attack)",  color=COLORS["green"], alpha=0.9)
ax.bar(x + 0.2, tactics_df_plot["xGA_per_game"], 0.4, label="xGA (defense)", color=COLORS["red"],   alpha=0.9)
ax.set_xticks(x); ax.set_xticklabels(tactics_df_plot["Season"])
ax.set_title("Expected Goals per Game", fontweight="bold", color=COLORS["dark"])
ax.set_ylabel("xG / xGA")
ax.set_ylim(0, 2.5)
ax.legend(fontsize=9)
for bar in ax.patches:
    h = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2, h + 0.02, f"{h:.2f}",
            ha="center", va="bottom", fontsize=8, color=COLORS["dark"])

plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.savefig(f"{OUTPUT_DIR}/fig1_season_overview.png", dpi=150, bbox_inches="tight",
            facecolor=COLORS["bg"])
plt.close()
print("✅ Figure 1 saved.")


# ═══════════════════════════════════════════════════════════════════════════════
#  FIGURE 2 — Top Scorers per Season
# ═══════════════════════════════════════════════════════════════════════════════

fig, axes = plt.subplots(1, 3, figsize=(16, 6))
fig.patch.set_facecolor(COLORS["bg"])
fig.suptitle("Real Madrid — Top Scorers by Season (La Liga)",
             fontsize=15, fontweight="bold", y=1.01, color=COLORS["dark"])

player_colors = {
    "Benzema":    "#EF9F27",
    "Vinicius":   "#E24B4A",
    "Rodrygo":    "#1D9E75",
    "Bellingham": "#378ADD",
    "Joselu":     "#888780",
    "Mbappe":     "#7F77DD",
}

for ax, season in zip(axes, ["2022-23", "2023-24", "2024-25"]):
    ax.set_facecolor(COLORS["bg"])
    df_s = scorers_df[scorers_df["Season"] == season].sort_values("Goals", ascending=True)
    colors = [player_colors.get(p, COLORS["gray"]) for p in df_s["Player"]]
    bars = ax.barh(df_s["Player"], df_s["Goals"], color=colors, alpha=0.9, height=0.6)
    ax.set_title(season, fontweight="bold", fontsize=13, color=COLORS["dark"])
    ax.set_xlabel("Goals")
    ax.set_xlim(0, 36)
    for bar, val in zip(bars, df_s["Goals"]):
        ax.text(val + 0.4, bar.get_y() + bar.get_height()/2,
                str(val), va="center", fontsize=10, fontweight="bold", color=COLORS["dark"])

plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/fig2_top_scorers.png", dpi=150, bbox_inches="tight",
            facecolor=COLORS["bg"])
plt.close()
print("✅ Figure 2 saved.")


# ═══════════════════════════════════════════════════════════════════════════════
#  FIGURE 3 — El Clasico Record & Injury Crisis Deep Dive
# ═══════════════════════════════════════════════════════════════════════════════

fig, axes = plt.subplots(1, 2, figsize=(15, 6))
fig.patch.set_facecolor(COLORS["bg"])
fig.suptitle("Real Madrid — El Clásico Record & Injury Crisis",
             fontsize=15, fontweight="bold", y=1.02, color=COLORS["dark"])

ax = axes[0]
ax.set_facecolor(COLORS["bg"])
result_colors = {"W": COLORS["green"], "L": COLORS["red"], "D": COLORS["amber"]}
bar_colors = [result_colors[r] for r in clasico_df["Result"]]
x = np.arange(len(clasico_df))
width = 0.35
b1 = ax.bar(x - width/2, clasico_df["RM_Goals"],    width, color=COLORS["blue"],  alpha=0.85, label="Real Madrid")
b2 = ax.bar(x + width/2, clasico_df["Barca_Goals"], width, color=COLORS["red"],   alpha=0.65, label="Barcelona")
ax.set_xticks(x)
ax.set_xticklabels(clasico_df["Date"], rotation=20, ha="right", fontsize=9)
ax.set_title("El Clásico Results (Goals)", fontweight="bold", color=COLORS["dark"])
ax.set_ylabel("Goals Scored")
ax.legend(fontsize=9)
for i, row in clasico_df.iterrows():
    color = result_colors[row["Result"]]
    label = f"{'✓' if row['Result']=='W' else '✗' if row['Result']=='L' else '~'}"
    ax.text(i, max(row["RM_Goals"], row["Barca_Goals"]) + 0.15,
            label, ha="center", fontsize=14, color=color, fontweight="bold")

ax = axes[1]
ax.set_facecolor(COLORS["bg"])
players = major_injuries["Player"] + " (" + major_injuries["Season"] + ")"
bar_colors2 = [COLORS["red"] if s == "2024-25" else COLORS["amber"] for s in major_injuries["Season"]]
bars = ax.barh(players, major_injuries["Months"], color=bar_colors2, alpha=0.9, height=0.6)
ax.set_title("Major ACL Injuries — Months Out", fontweight="bold", color=COLORS["dark"])
ax.set_xlabel("Months Sidelined")
for bar, val in zip(bars, major_injuries["Months"]):
    ax.text(val + 0.15, bar.get_y() + bar.get_height()/2,
            f"{val} mo", va="center", fontsize=9, color=COLORS["dark"])
p1 = mpatches.Patch(color=COLORS["red"],   label="2024-25 injury")
p2 = mpatches.Patch(color=COLORS["amber"], label="2023-24 injury")
ax.legend(handles=[p1, p2], fontsize=9)

plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/fig3_clasico_injuries.png", dpi=150, bbox_inches="tight",
            facecolor=COLORS["bg"])
plt.close()
print("✅ Figure 3 saved.")


# ═══════════════════════════════════════════════════════════════════════════════
#  FIGURE 4 — Radar Chart: Tactical Profile
# ═══════════════════════════════════════════════════════════════════════════════

categories = ["Win %", "Goals/game", "Clean sheets", "xG/game", "Possession %", "Shots/game"]
season_stats = {
    "2022-23": [63.2, 1.97, 13, 1.72, 53.1, 14.2],
    "2023-24": [76.3, 2.29, 18, 2.01, 56.2, 16.1],
    "2024-25": [68.4, 2.00, 12, 1.68, 51.8, 13.9],
}
maxes = [100, 3.0, 25, 2.5, 65, 20]

def normalize(vals, maxes):
    return [v/m*100 for v, m in zip(vals, maxes)]

N = len(categories)
angles = np.linspace(0, 2*np.pi, N, endpoint=False).tolist()
angles += angles[:1]

fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(polar=True))
fig.patch.set_facecolor(COLORS["bg"])
ax.set_facecolor(COLORS["bg"])

radar_colors = {"2022-23": COLORS["amber"], "2023-24": COLORS["gold"], "2024-25": COLORS["red"]}
for season, vals in season_stats.items():
    norm = normalize(vals, maxes)
    norm += norm[:1]
    ax.plot(angles, norm, linewidth=2.5, color=radar_colors[season], label=season)
    ax.fill(angles, norm, alpha=0.08, color=radar_colors[season])

ax.set_xticks(angles[:-1])
ax.set_xticklabels(categories, fontsize=11, color=COLORS["dark"])
ax.set_ylim(0, 100)
ax.set_yticks([25, 50, 75, 100])
ax.set_yticklabels(["25%", "50%", "75%", "100%"], fontsize=8, color=COLORS["gray"])
ax.set_title("Tactical Profile — Normalized Comparison\nReal Madrid La Liga 2022–2025",
             fontsize=13, fontweight="bold", pad=20, color=COLORS["dark"])
ax.legend(loc="upper right", bbox_to_anchor=(1.35, 1.15), fontsize=11)

plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/fig4_radar_profile.png", dpi=150, bbox_inches="tight",
            facecolor=COLORS["bg"])
plt.close()
print("✅ Figure 4 saved.")


# ═══════════════════════════════════════════════════════════════════════════════
#  EXPORT DATA TO CSV
# ═══════════════════════════════════════════════════════════════════════════════

seasons_df.to_csv(f"{OUTPUT_DIR}/seasons_summary.csv", index=False)
injuries_df.to_csv(f"{OUTPUT_DIR}/injuries_by_season.csv", index=False)
major_injuries.to_csv(f"{OUTPUT_DIR}/major_injuries.csv", index=False)
scorers_df.to_csv(f"{OUTPUT_DIR}/top_scorers.csv", index=False)
clasico_df.to_csv(f"{OUTPUT_DIR}/el_clasico_record.csv", index=False)
tactics_df.to_csv(f"{OUTPUT_DIR}/tactical_stats.csv", index=False)

print("\n✅ All CSVs exported.")
print("\n🎯 Key Findings:")
print(f"   • 2024-25 injuries: {injuries_df[injuries_df['Season']=='2024-25']['Total'].values[0]} (↑{injuries_df[injuries_df['Season']=='2024-25']['Total'].values[0] - injuries_df[injuries_df['Season']=='2022-23']['Total'].values[0]} vs 2022-23)")
print(f"   • Points drop 2023-24 → 2024-25: {seasons_df[seasons_df['Season']=='2023-24']['Points'].values[0]} → {seasons_df[seasons_df['Season']=='2024-25']['Points'].values[0]} (-{seasons_df[seasons_df['Season']=='2023-24']['Points'].values[0] - seasons_df[seasons_df['Season']=='2024-25']['Points'].values[0]})")
print(f"   • Goals conceded spike: {seasons_df[seasons_df['Season']=='2023-24']['GA'].values[0]} → {seasons_df[seasons_df['Season']=='2024-25']['GA'].values[0]} (↑{seasons_df[seasons_df['Season']=='2024-25']['GA'].values[0] - seasons_df[seasons_df['Season']=='2023-24']['GA'].values[0]})")
print(f"   • El Clásico: Won 3/3 in first two seasons, Lost 3/3 in 2024-25")
print(f"   • Possession dropped: 56.2% → 51.8% (tactical shift under Ancelotti)")
print("\n✅ Project complete! All files saved to ./output/")
