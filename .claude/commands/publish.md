---
description: Commit, open a PR, merge to main and report the live GitHub Pages URL
argument-hint: [short description of the change]
---
Publish the current work to GitHub Pages. Never push directly to `main`.

1. Check: `git status`, the current branch and `gh auth status`. Warn me if anything staged looks confidential (real client data, the company's full name, credentials).
2. If on `main`, create a branch: `proto/<prototype-name-or-update>-<yyyymmdd-hhmm>`.
3. Make sure `index.html` lists every folder in `prototypes/`, then stage and commit everything with a short message (use `$ARGUMENTS` if given).
4. `git push -u origin <branch>`.
5. With gh signed in: `gh pr create --base main --fill`, then `gh pr merge --squash --delete-branch`, then `git checkout main && git pull`.
   Without gh: give me the "Compare & pull request" link for the branch and wait for me to merge it.
6. Wait for Pages to rebuild (`gh api repos/designfunction/df-np-1.0/pages/builds/latest --jq .status` until `built`, checking every 15 seconds for up to 3 minutes).
7. Report the live links: gallery https://designfunction.github.io/df-np-1.0/ and each changed prototype `https://designfunction.github.io/df-np-1.0/prototypes/<name>/`.
