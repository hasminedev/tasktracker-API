# Contributing to TaskTracker API

## 1. Selecting a task

- Select the highest-priority issue from the Ready column.
- Assign the issue to yourself.
- Move the issue to In progress.
- Respect the board's WIP limits:
  - Ready: 4
  - In progress: 2
  - Review: 2

## 2. Branching strategy

- Always start from an up-to-date `main` branch.
- Create a separate branch for each task.
- Use the following naming convention:

  `type/short-description`

Examples:
- `feat/delete-task`
- `feat/filter-tasks`
- `fix/empty-title`
- `docs/api-documentation`

Never implement features directly on `main`.

## 3. Commit conventions

Use Conventional Commits:

`type(scope): summary`

Examples:
- `feat(tasks): add delete endpoint`
- `fix(tasks): handle missing task`
- `test(tasks): add deletion tests`
- `docs(api): update endpoint documentation`

Reference the related issue in the commit body when applicable.

## 4. Pull request workflow

1. Push your branch to GitHub.
2. Open a pull request targeting `main`.
3. Complete the pull request template.
4. Reference the issue using `Closes #<issue-number>`.
5. Request a review.
6. Address review comments and resolve conversations.
7. Merge using a merge commit after approval.
8. Delete the feature branch after merging.

Direct pushes to `main` are not allowed.

## 5. Definition of Done (DoD)

A task is considered complete when:

- [ ] All acceptance criteria are satisfied.
- [ ] New behaviour is covered by automated tests.
- [ ] `make lint` passes.
- [ ] `make test` passes.
- [ ] The pull request has been reviewed and approved.
- [ ] All review conversations are resolved.
- [ ] README documentation is updated when the API changes.
- [ ] Changes are merged into `main`.
- [ ] The associated issue is closed and the project card is moved to Done.


