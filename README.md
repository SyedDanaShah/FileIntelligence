# FileIntelligence

**Intelligent File Management and Duplicate Detection System**

FileIntelligence is an open-source project with two prototype applications in one repository. Python scans local storage on the desktop. Laravel coordinates cloud scans through a web interface, starting with Google Drive. The learning goal is to compare the same workflow in both languages.

**Start here** — [Current progress and next action](PROJECT_STATUS.md#15-immediate-next-actions) · [Feature comparison](docs/FEATURE_COMPARISON.md) · [Workflow comparison](docs/WORKFLOW_COMPARISON.md)

## Introduction

Managing large numbers of files across computers, external hard drives and backup directories can be time-consuming. Duplicate files consume unnecessary storage space, complicate file organization and make data management less efficient.

FileIntelligence aims to address these challenges by providing a reliable, efficient and user-friendly file management solution.

The project is designed with modularity, maintainability, performance and data safety in mind.

## Project Objectives

- Detect duplicate files based on file content rather than filenames alone.
- Reduce unnecessary storage consumption.
- Simplify file organization and management.
- Provide safe and controlled file deletion.
- Support large directories and external storage devices.
- Establish a modular architecture that supports future expansion.

## Feature goals

### Duplicate Detection

- Directory and subdirectory scanning.
- Content-based file comparison.
- Duplicate file grouping.
- Detection of identical files with different filenames.
- File size and modification date analysis.

### File Management

- Individual and multiple file selection.
- Protected files and directories.
- Safe deletion and recovery options.
- File operation progress reporting.
- File operation history.

### Storage Analysis

- Total storage usage analysis.
- Duplicate storage consumption analysis.
- Potential storage savings estimation.
- File type distribution analysis.

### User Interface

- Desktop graphical user interface.
- Interactive scan results.
- Search and filtering capabilities.
- Real-time progress indicators.
- Clear error and operation feedback.

## Technology Stack

| Technology | Purpose | Status |
|---|---|---|
| Python | Desktop application | Selected |
| PHP and Laravel | Web application | Selected |
| Google Drive | First cloud integration | Read-only prototype |
| Git | Version control | Selected |
| GitHub | Repository and project management | Selected |
| SQLite | Desktop inventory and settings | Prototype |
| Tkinter | Desktop application interface | Prototype |
| SHA-256 | File content identification | Prototype |
| Testing Framework | Software quality assurance | Under evaluation |

Additional technologies will be selected based on technical requirements, performance, maintainability and compatibility.

## Development Approach

FileIntelligence follows a structured software engineering approach focused on:

- Modular software architecture.
- Separation of concerns.
- Readable and maintainable code.
- Incremental development.
- Version control and change tracking.
- Automated and manual testing.
- Continuous documentation.
- Security and data protection.

The project will evolve through clearly defined development phases, with each phase introducing and validating specific capabilities.

## Run the prototypes

[Setup instructions and sample exercise](docs/RUN_PROTOTYPES.md)

| Application | Start in | What you can try |
|---|---|---|
| Python desktop | [desktop/python](desktop/python) | Scan local and removable volumes together, protect folders and review files before recycling |
| Laravel web | [web/laravel](web/laravel) | Compare sample folders, or connect Google Drive for read-only metadata review |

Both versions retain the V3 folder list, recommendations, filters and grouped results. Start with the web demo for a three-file comparison without credentials. Live Drive access and Windows external-drive recycling still need acceptance testing on this build. No stable release is available.

## Project Documentation

| Document | Description |
|---|---|
| [AGENTS.md](AGENTS.md) | AI development guidelines and engineering standards |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Technical architecture and design decisions |
| [PROJECT_STATUS.md](PROJECT_STATUS.md) | Development progress and known limitations |
| [ROADMAP.md](ROADMAP.md) | Development phases and future objectives |

## Data Safety

FileIntelligence is designed to prioritize user data protection.

File scanning should be non-destructive by default. Destructive operations must require explicit user confirmation and appropriate safety checks.

Users should maintain backups of important files before performing file management operations.

## Learning and Professional Development

FileIntelligence also serves as a personal software engineering portfolio and practical learning project.

The project provides opportunities to develop knowledge and experience in:

- Python programming.
- Data structures and algorithms.
- File system operations.
- Hashing and content comparison.
- Database management.
- Desktop application development.
- Software architecture.
- Performance optimization.
- Software testing and debugging.
- Git and GitHub workflows.
- Technical documentation.
- AI-assisted software development.

AI tools are used as development assistants and technical learning resources, with an emphasis on understanding, reviewing and validating implementations.

## Contributing

Feedback, suggestions and bug reports are welcome.

Issues may be submitted through the GitHub Issues section.

Contribution guidelines will be established as the project develops.

## License

This project is licensed under the MIT License.

See the [LICENSE](LICENSE) file for more information.

## Author

**Syed Dana Shah**

Bachelor of Mathematics  
International Islamic University Malaysia (IIUM)

Interests include software engineering, automation, mathematical problem-solving and intelligent system development.

GitHub: [SyedDanaShah](https://github.com/SyedDanaShah)

---

FileIntelligence — Making file management smarter, safer and more efficient.
