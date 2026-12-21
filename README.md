# Technology and Finance Glossary

A searchable glossary that runs as a plain website. There is no server program, database or framework.

## Change an entry

Edit `glossary.md`. It is the only file you need to touch. An entry looks like this:

```
**term:** the definition, on one line.
*Example:* an example, on one line.
*Other meaning:* a short note, if the word also means something else.
```

- Leave a blank line between entries, and keep each entry under its letter heading.
- The example and the note are optional.
- If a word needs two entries, put the meaning in parentheses: `**index (array):**` and `**index (database):**`.
- Glossary words inside a definition become links on their own. To link a word that the build leaves alone, put it in *italics*.
- A term's web address comes from its name, so renaming a term breaks links already shared to it.

Commit the change to the `main` branch and push. GitHub rebuilds and publishes the site, usually within a minute or two. If an entry is malformed, publishing stops, the old site stays up, and the Actions tab says which line to fix.

## Publish it the first time

1. Create an empty public repository on GitHub.
2. In the new repository, open **Settings > Pages** and set **Source** to **GitHub Actions**.
3. From this folder, push the files:

   ```
   git init -b main
   git add .
   git commit -m "Add the glossary site"
   git remote add origin https://github.com/YOUR-ACCOUNT/YOUR-REPOSITORY.git
   git push -u origin main
   ```

4. When the run in the **Actions** tab finishes, the site is at `https://YOUR-ACCOUNT.github.io/YOUR-REPOSITORY/`.

Use Git, not the upload page on the GitHub website. The `.github` folder is hidden on a Mac and is easy to miss, and nothing is published without it.

## Host it somewhere else

Copy the `site` folder to any web server. It works from any folder and needs no changes.

## Link to a term

Use the **Copy link** button on any entry. Addresses look like this:

- `.../#settlement` opens one term.
- `.../#branch` is a shorter form of `.../#branch-version-control`.
- `.../#letter/S` opens one letter.
- `.../#search/order` opens a search.

## Try it on your own computer

You need Python 3 and nothing else.

```
python3 build.py
python3 check.py
python3 -m http.server --directory site
```

Then open `http://localhost:8000`. Opening `index.html` by double-clicking does not work, because browsers block pages opened that way from loading the glossary data.

## What is in here

| File | What it does |
|---|---|
| `glossary.md` | The glossary. The only file you edit. |
| `build.py` | Turns `glossary.md` into `site/glossary.json`. The lists at the top control which words are not linked. |
| `check.py` | Checks the entries and links, and that certain names do not appear in the project. |
| `site/index.html`, `style.css`, `app.js` | The page, its layout, and its search. |
| `site/glossary.json` | Made by `build.py`. Don't edit it. |
| `site/vendor/fuse.min.js` | [Fuse.js](https://www.fusejs.io/) 7.5.0, the search library, unmodified. Apache License 2.0, included beside it. |
| `.github/workflows/publish.yml` | Builds, checks and publishes on each push to `main`. |

The site collects nothing about its visitors. The "recently viewed" list stays in each visitor's own browser.
