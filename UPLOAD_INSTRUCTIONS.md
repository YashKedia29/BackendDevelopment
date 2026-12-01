# Uploading to GitHub and enabling GitHub Pages

Target: <https://github.com/YashKedia29/BackendDevelopment> (currently empty). To run the projects locally first, see [SETUP_INSTRUCTIONS.md](SETUP_INSTRUCTIONS.md); for a summary of the changes, see [WHAT_CHANGED_FOR_YASH.md](WHAT_CHANGED_FOR_YASH.md).

## 1. Before you push

* Read [SCREENSHOT_INVENTORY.md](SCREENSHOT_INVENTORY.md) and [REPOSITORY_COMPARISON.md](REPOSITORY_COMPARISON.md). 91 screenshots are copies from another student's repository and show their identity.
* Make sure no `.env` file is present (only `.env.example` files should be committed). `.gitignore` already excludes `.env`, `node_modules/`, `.venv/` and SQLite databases.

## 2. Push the repository (Windows PowerShell)

Unzip `Yash_Kedia_BackendDevelopment_Final.zip`, then from inside the extracted `BackendDevelopment` folder:

```powershell
git init -b main
```

```powershell
git add -A
```

```powershell
git status
```

Check that `git status` lists no `.env`, `node_modules` or `.venv` paths, then:

```powershell
git commit -m "Backend Development coursework"
```

```powershell
git remote add origin https://github.com/YashKedia29/BackendDevelopment.git
```

```powershell
git push -u origin main
```

GitHub asks you to sign in the first time (browser sign-in or a personal access token). Because the GitHub repository is empty, no force push is needed.

## 3. Enable GitHub Pages

1. Open <https://github.com/YashKedia29/BackendDevelopment/settings/pages>.
2. Under **Build and deployment**, set **Source** to **Deploy from a branch**.
3. Set **Branch** to `main` and the folder to **`/docs`**, then **Save**.
4. After a minute or two the site is live at <https://yashkedia29.github.io/BackendDevelopment/>.

`docs/.nojekyll` is included, so GitHub serves the files as they are.

## 4. Updating the site later

The pages in `docs/` are generated. After editing a README or `tools/coursework.json`:

```powershell
pip install -r tools/requirements.txt
```

```powershell
python tools/build_docs.py
```

Commit and push the regenerated `docs/` together with your change.
