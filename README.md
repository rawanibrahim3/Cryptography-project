# CG website

Static website (HTML, CSS and JavaScript only, no build step).

## Publish on GitHub Pages
1. Create a new repository on GitHub and upload **all files and the `assets` folder** from this zip (keep `index.html` in the root).
2. Open **Settings > Pages**.
3. Under **Build and deployment**, choose **Deploy from a branch**, pick the `main` branch and the `/ (root)` folder, then **Save**.
4. After a minute the site is live at `https://YOUR-USERNAME.github.io/REPO-NAME/`.

## Files
- `index.html` home page
- `investigations.html`, `case1.html`, `case2.html` investigations
- `prisoner.html`, `level1.html`, `level2.html`, `level3.html` the Prisoner game
- `algorithms.html`, `playground.html` algorithm explanations and interactive tools
- `steganography.html` hide and reveal messages in images
- `assets/` images and videos

Progress in the Prisoner game is saved in the browser (localStorage), so it needs to be opened over http(s) (GitHub Pages), not by double-clicking the files.
