# Podchaser: compare two podcasts

> Draft from Steven's brief, wireframe and the case study board. Open questions are marked **TBC**.

## 1. Wireframe or sketch
- ![Wireframe](wireframe.png)
- Left: two podcast profile cards side by side (artwork, publisher, title, categories, rating, follow, tabs). Above them: "Run a campaign query for 6 weeks" and "Select metrics".
- Right: "Advertising recommendations" side panel, closable. Shows estimated advertising cost per week, total estimated cost per week, and two line charts over the last 12 months: cost trend (£) and audience trend (#), one line per podcast.
- Fixed: side-by-side comparison, recommendation panel. Open: which metrics, how the campaign query works.

## 2. Problem
Brands choosing where to advertise can't easily compare two podcasts on the things that matter for spending a budget: cost, category fit and audience reach.

## 3. User
A marketer at a sports or fitness tracker brand with a set budget, looking for the best podcast to advertise on.

## 4. Job to be done
When I'm planning a podcast campaign, I want to compare two shortlisted podcasts side by side on cost, category and audience, so I can spend my budget where it reaches the right listeners.

## 5. Key screen or flow
Wider flow from the board: open advertising and set a budget → search for opportunities → configure search → filter results → **compare top results** (this prototype).

1. Compare view with two podcasts side by side.
2. Set the campaign length (default 6 weeks) and choose which metrics to show.
3. Open the recommendation side panel.

## 6. States to show
- [x] Default, with realistic data
- [ ] Empty (no podcasts selected) **TBC**
- [ ] Loading (skeleton)
- [ ] Error or missing values (e.g. no cost estimate for one podcast)
- [ ] Other: swap a podcast **TBC**

## 7. Data
- **File:** `data/podcasts.csv` (made-up sample data: Monocle on Design and 99% Invisible from the wireframe, plus four invented sports and fitness shows)
- **What one row is:** one podcast in one month (12 months, Dec 2025 to Nov 2026). Podcast details repeat on each row.

| Column | Type | Drives which part of the UI |
| --- | --- | --- |
| podcast_id, podcast, publisher, description | text | Card header, picker, description |
| categories (separated by `;`) | category | Category badges, category match |
| rating, rating_count | number | Stars and rating text |
| episodes_per_week | number | Frequency text, campaign reach |
| month | date (YYYY-MM) | Trend chart x-axis |
| listeners_per_episode | number | Listeners, reach, growth, audience chart |
| cost_per_week_gbp | number | Costs, cost per 1,000 listens, cost chart |

- **Numbers on screen and how they're worked out** (latest month with a value):
  - Campaign cost = cost per week × campaign weeks (whole campaign)
  - Campaign reach = listeners per episode × episodes per week × weeks
  - Cost per 1,000 listens = campaign cost ÷ reach × 1,000
  - Category match = podcast categories that are brand themes ÷ all its categories
  - Audience growth = latest listeners ÷ first month's listeners − 1
- **Recommendation:** a podcast within budget beats one over budget. Otherwise one point each for cost per 1,000 listens, category match, reach and growth; a tie goes to cost per 1,000 listens. The panel names the winner and lists the reasons, with the trend charts as evidence.

## 8. Out of scope
Buying ad slots, campaign management, competitor ("where are competitors advertising") view, unless confirmed.
