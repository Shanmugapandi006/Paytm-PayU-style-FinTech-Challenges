# Day 5 – GitHub Repository Setup

### Suggested repository name
`Paytm_FinTech_Challenge`

### Initialise and commit this local project
Run these commands from the project root folder:

```powershell
git init
git add .
git status
git commit -m "Week 1: Paytm FinTech baseline and Python practice"
```

### Connect to GitHub
1. Sign in to the GitHub account that should own the repository.
2. Create a new repository named `Paytm_FinTech_Challenge`.
3. Copy the repository URL shown by GitHub.
4. Add that exact URL as the remote:

```powershell
git remote add origin <PASTE-YOUR-REPOSITORY-URL>
git branch -M main
git push -u origin main
```

Replace the angle-bracketed text with the actual URL. Do not paste the placeholder literally.

### Verify the Git identity
```powershell
git config user.name
git config user.email
```

These commands show the commit author identity configured locally. They do not necessarily tell you which GitHub account is authenticated in the browser or credential manager. Check that the intended GitHub account is signed in before pushing.

### Repository evidence
After successfully pushing, capture a screenshot of the GitHub repository page showing the repository name and uploaded files. Do not claim the repository is online until you have verified the push.
