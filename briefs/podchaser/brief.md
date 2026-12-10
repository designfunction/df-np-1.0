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
- **File:** **TBC** (`data/podcasts.csv`)
- **What one row is:** **TBC** (one podcast, or one podcast per month for the trend charts)
- **Columns (candidate, from the board):**

| Column | Type | Drives which part of the UI |
| --- | --- | --- |
| name, publisher, artwork | text | Podcast card header |
| category / themes | category | Card tags, category match |
| rating, rating count | number | Card |
| estimated cost per week (£) | number | Budget metric, recommendation |
| listeners per episode, total listeners | number | Audience metric |
| month | date | 12-month cost and audience trend charts |

- **Numbers on screen and how they're worked out:** Total campaign cost = cost per week × campaign weeks **TBC**.

## 8. Out of scope
Buying ad slots, campaign management, competitor ("where are competitors advertising") view, unless confirmed.
