# Throttle-Site

The site of Throttle, https://throttle.health (GitHub Pages).

## App images

Every app image comes from one fixed set in `assets/app/`. Replace a file under the same name and it changes everywhere it is used. No page needs an edit: `assets/app/images.css` gives each image its frame and crop.

| File | Screen | Size in pixels | Used on |
|---|---|---|---|
| `readiness.jpg` | Readiness | 900 x 1240 to 2800 | Home, FAQ |
| `sleep.jpg` | Sleep score and its parts | 900 x 1240 to 2800 | Home, Features |
| `plan.jpg` | A run plan | 900 x 1240 to 2800 | Home |
| `plan-run.jpg` | Today's run of a plan | 900 x 1240 to 2800 | Home |
| `effort.jpg` | A workout with heart rate and effort | 900 x 1240 to 2800 | FAQ |
| `run.jpg` | Running dynamics | 900 x 1240 to 2800 | Features, slides |
| `insights.jpg` | Insights of the Journal | 900 x 1240 to 2800 | Features, slides |
| `goals.jpg` | Two goals side by side | 900 x 497 | FAQ |
| `watch-workout.jpg` | A workout on Apple Watch | 422 x 514 | Home, Features, FAQ |

Made-up data only. An `alt` text never names a number, so it stays true when an image changes. No photos of a Watch on a wrist: they cannot be made automatically.

`python3 tools/check_images.py` checks the names, the sizes and the pages. GitHub runs it on every pull request.

## Moving examples

These are drawn in code, because a screenshot cannot move. They do not change with the images. Look at them only when the app's design changes:

| Example | Page | Code |
|---|---|---|
| The three rings of Today and Your day | Home, top | `index.html`, `assets/home.js` |
| Rating a strength session | Home, "Heavy lifts count" | `index.html`, `assets/home.js` |
| The heart rate chart | Features, "Whatever you train" | `features/index.html`, `assets/features.js` |
| The workout replay | Features, "For runners" | `features/index.html`, `assets/features.js` |
| The goal rings and their colour | Features, "Goals" | `features/index.html`, `assets/features.js` |
