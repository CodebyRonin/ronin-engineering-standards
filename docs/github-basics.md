# Give your project a home on GitHub

This guide helps a beginner create a GitHub account and a place to save a new project's plan and code. Follow only the steps you still need. Existing projects keep their repository, files and history.

## Why use GitHub?

A **repository**, often called a **repo**, is your project's files plus their saved change history. GitHub gives that repository an online home so you can keep versions of your work, review changes and share the project with chosen collaborators. A saved change is called a **commit**. See [GitHub's beginner walkthrough](https://docs.github.com/en/get-started/using-github/hello-world).

For RES, this gives the plan, decisions and current progress a home that another developer or AI can find. Your helper still needs access and instructions to read them. Only files you actually save and upload are available there; GitHub does not automatically save everything on your computer.

## 1. Create your account

Open [GitHub signup](https://github.com/signup), create your personal account and verify your email. Enable two-factor authentication, which adds a second sign-in check. Complete sign-in and account verification yourself; keep passwords, recovery codes and access tokens out of project files and AI conversations. [Official account instructions](https://docs.github.com/en/account-and-profile/how-tos/account-management/creating-an-account-on-github).

**You are ready when:** you can sign in and see your own account.

## 2. Create a repository for a new project

**Already have code or a repository?** Ask your helper to inspect it first and connect the existing project. Do not create a second history, replace its README or change its visibility just to use RES. The steps below are for an empty new project.

1. Open [New repository](https://github.com/new?visibility=private).
2. Check the owner is your intended account. Choose a simple name, such as `reading-list`, and a one-sentence description.
3. Choose **Private** unless you intend to share the source publicly. Confirm the setting yourself; do not rely only on the link's preset.
4. Select **Add a README file**. This will hold your project's introduction and first plan.
5. Leave optional choices unchanged if you have not decided them. Your project's license is a separate decision from RES's license.
6. Select **Create repository** and confirm its name, owner and visibility on the resulting page.

Create a repository for your own project. You do not need to copy or fork the entire RES repository to use its guidance. [GitHub's repository-creation instructions](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository).

## 3. Save your first plan

Open README.md in your new repository and use its edit button. Add your [agreed plan](getting-started.md#2-agree-the-first-version): who it helps, the first useful result, what can wait and how you will check it. Select **Commit changes**, give the save a short description such as “Record the first project plan,” and confirm. For an existing team workflow, use its review process. [GitHub's editing walkthrough](https://docs.github.com/en/get-started/using-github/hello-world#step-3-make-and-commit-changes).

**You are ready when:** refreshing the page still shows your plan and its saved change.

## 4. Open the same project in your coding tool

If your browser-based coding tool supports a GitHub connection, connect this repository and confirm its owner/name. Use the tool's supported sign-in flow and limit access to the intended project where possible.

For a local editor, you need a **clone**: a working copy on your computer. One visual option is GitHub Desktop. After installing it and signing in, open your repository on GitHub, select **Code → Open with GitHub Desktop**, choose a local folder and select **Clone**. Then open that folder in your editor or AI coding tool. [Official cloning steps](https://docs.github.com/en/desktop/adding-and-cloning-repositories/cloning-a-repository-from-github-to-github-desktop).

Use [GitHub Desktop's getting-started guide](https://docs.github.com/en/desktop/overview/creating-your-first-repository-using-github-desktop) for installation links and a visual tour. If your environment cannot use it, ask your helper for the supported connection method; you can continue planning on GitHub in the meantime.

**You are ready when:** your tool can read this project's saved plan and identifies the correct repository or folder.

## 5. Learn the saving habit

Saving a file on your computer, committing it and uploading it are separate steps. A **push** sends local commits to GitHub; a **pull** brings remote changes into your local copy. In GitHub Desktop, review the selected files, write a short description, commit to the intended branch and use **Push origin** when authorized. Verify the saved version appears on GitHub. [Desktop saving workflow](https://docs.github.com/en/desktop/overview/creating-your-first-repository-using-github-desktop#part-5-making-committing-and-pushing-changes).

Before uploading code, have your helper configure the project's `.gitignore` file to exclude secrets and generated files, and review the actual changes. Keep passwords, credentials and private customer data out of the repository, even when it is private. Saving code online is separate from launching it, although an existing project's push or merge may trigger deployment; check its workflow first.

As you start building, learn **branches** (separate lines of work) and **pull requests** (proposed changes for review). Follow the project's agreed checks and approval process before combining changes. [GitHub's practice exercise](https://docs.github.com/en/get-started/using-github/hello-world) introduces both.

**Next:** return to [RES setup and your first build task](getting-started.md#4-add-the-res-guidance-you-want). You have a place to save the plan; now use it to guide the work.
