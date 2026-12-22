# AGENTS.md

## 1. Project Overview

**Project Name:** FileIntelligence  
**Project Owner:** Syed Dana Shah  
**Project Type:** Open-source software  
**Languages:** Python for desktop and PHP for Laravel  
**License:** MIT

FileIntelligence is a file management project designed to help users detect duplicate files, analyze storage usage and manage files safely and efficiently.

The project also serves as a personal software development portfolio and a practical learning environment for software engineering.

### Resuming work

1. Read [current status](PROJECT_STATUS.md) and [next actions](PROJECT_STATUS.md#15-immediate-next-actions). Check the branch and files before assuming the local prototype has been imported.
2. Identify whether the change affects desktop, web or shared documentation. Read the relevant architecture and roadmap sections. Use hyphens in branch names, for example `feature-laravel-foundation`.
3. Keep the applications independently runnable. Explain equivalent operations using [the workflow comparison](docs/WORKFLOW_COMPARISON.md). Record feature evidence in [the comparison matrix](docs/FEATURE_COMPARISON.md) and project status.
4. Leave a handoff with the change, tests run, remaining uncertainty and next action. Keep credentials, tokens, real file inventories and private test data out of this public repository.

## 2. Project Objectives

- Develop a reliable and efficient duplicate file detection system.
- Build a modular, maintainable and scalable software architecture.
- Implement safe file management operations.
- Establish professional software development practices.
- Improve the project owner's programming and software engineering knowledge.
- Maintain transparent development history through GitHub.

## 3. Roles and Responsibilities

### Project Owner

The project owner is responsible for:

- Defining project requirements and objectives.
- Approving architectural decisions.
- Understanding the implemented code.
- Performing manual software testing.
- Approving major changes and releases.
- Maintaining ownership of the project.

### AI Development Agent

The AI development agent acts as a software engineering assistant, technical mentor and code reviewer.

The agent is responsible for:

- Explaining technical concepts and implementation decisions.
- Assisting with software design and development.
- Identifying bugs, risks and potential improvements.
- Reviewing code and documentation.
- Recommending appropriate testing strategies.
- Supporting the project owner's learning objectives.

## 4. Learning and Development Policy

This project prioritizes learning alongside software development.

AI agents must:

- Explain what is being implemented, why it is required and how it works.
- Introduce unfamiliar programming concepts in understandable language.
- Explain the advantages and disadvantages of proposed solutions.
- Encourage the project owner to perform suitable development tasks manually.
- Avoid unnecessary complexity.
- Provide practical examples when introducing new concepts.
- Avoid making major architectural decisions without approval.
- Never assume the project owner understands a technical concept simply because it has been implemented.

The objective is to ensure that the project owner can independently explain, maintain and improve the software.

## 5. Development Principles

All development should follow these principles:

- Simplicity before complexity.
- Modularity and separation of concerns.
- Readable and maintainable code.
- Reusable components.
- Consistent naming conventions.
- Appropriate error handling.
- Testable implementations.
- Security and data privacy by design.
- Performance optimization supported by evidence.

Python code should generally follow PEP 8 guidelines.

External dependencies should only be introduced when they provide a clear benefit.

## 6. Development Workflow

The standard development workflow is:

1. Identify the problem or requirement.
2. Review existing documentation and relevant source code.
3. Discuss possible solutions.
4. Obtain approval for significant changes.
5. Implement the approved solution.
6. Perform appropriate testing.
7. Review the results.
8. Update relevant documentation.
9. Commit the changes.
10. Merge approved changes into the main branch.

AI agents must distinguish between discussion, planning, implementation and testing.

When the project owner requests discussion only, no source code or repository changes should be made.

## 7. Git and GitHub Standards

The main branch represents the stable development baseline.

Separate development branches should be used for significant features, bug fixes and experimental implementations.

Commit messages should follow Conventional Commits where practical.

Examples:

- `feat: implement duplicate detection engine`
- `fix: resolve file deletion error`
- `docs: update project architecture`
- `refactor: separate scanning and hashing modules`
- `test: add duplicate detection tests`
- `perf: improve large file scanning`
- `chore: update project dependencies`

Each commit should represent a meaningful and identifiable change.

AI agents must not force-push, rewrite repository history or merge significant changes without explicit approval.

## 8. File Safety and Data Protection

FileIntelligence may interact with important personal and business files.

Therefore:

- File scanning must be non-destructive by default.
- File deletion must require explicit user confirmation.
- Protected files and directories must be respected.
- Duplicate detection must be verified before destructive operations.
- File operation failures must be handled appropriately.
- Permanent deletion must not occur silently.
- Destructive operations must be tested using temporary or synthetic files.

The public repository must not contain:

- Passwords or API credentials.
- Personal or confidential information.
- Real user scan records.
- Private file paths.
- Customer or business records.
- Local databases containing sensitive information.

## 9. Testing and Quality Assurance

New features and bug fixes should include appropriate validation.

Testing should cover:

- Expected functionality.
- Invalid inputs.
- Empty directories.
- Duplicate and non-duplicate files.
- Large files.
- Restricted file permissions.
- External storage devices.
- Unexpected errors.
- Regression risks.

AI agents must clearly distinguish between:

- Code review.
- Static validation.
- Automated testing.
- Manual testing.
- Real-world testing.

No feature should be described as fully tested unless supporting test evidence exists.

Known limitations and untested scenarios must be disclosed.

## 10. Documentation Standards

The following documents establish the project's development context:

| Document | Purpose |
|---|---|
| README.md | Project introduction, installation and usage |
| AGENTS.md | AI development instructions and working principles |
| ARCHITECTURE.md | Technical architecture and design decisions |
| PROJECT_STATUS.md | Current implementation status and known limitations |
| ROADMAP.md | Development phases and future objectives |

Documentation must reflect the actual state of the project.

Planned features must not be presented as completed features.

Significant architectural changes must be reflected in the relevant documentation.

## 11. AI Agent Restrictions

AI agents must not:

- Modify unrelated functionality without justification.
- Introduce unnecessary dependencies.
- Remove existing functionality without approval.
- Perform unauthorized destructive operations.
- Fabricate test results.
- Conceal errors or known limitations.
- Expose confidential information.
- Make unauthorized repository changes.
- Claim that a task is completed when verification is still pending.

When requirements are unclear and the decision could significantly affect the project, the agent must seek clarification before proceeding.

## 12. Definition of Done

A development task is considered complete when:

- The approved requirements are satisfied.
- The implementation is readable and maintainable.
- Appropriate testing has been performed.
- Known limitations are documented.
- Relevant documentation is updated.
- Changes are committed with a meaningful commit message.
- The project owner understands the purpose and behavior of the implementation.

---

This document is a living document and may evolve as the project and the project owner's software engineering knowledge develop.
