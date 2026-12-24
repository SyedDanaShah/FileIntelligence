# FileIntelligence — System Architecture

## Prototype implementation

The [code comparison](docs/WORKFLOW_COMPARISON.md) maps the current modules. The desktop prototype uses Tkinter and SQLite. The Laravel prototype uses Blade, JavaScript, browser directory handles and PHP SHA-256 on loopback. It runs independently of Python. Keep the V3 layout for this comparison. The desktop shell, CustomTkinter, accounts and expanded persistence described later are longer-term proposals.

## Two applications in one repository

The agreed design keeps a Python desktop application for local and removable storage and a Laravel web application for local comparisons and eventually authorized cloud storage. Each owns its dependencies, runtime and tests. They share documentation, terminology and test scenarios. Neither application requires the other to run.

Chrome enumerates files and sends sizes to PHP. PHP selects nonempty repeated sizes, hashes blocks with authenticated state and groups results by size and digest. Browser handles remain in IndexedDB. Bind only to 127.0.0.1. Do not publish these routes or forward their port.

In a future cloud phase the web application will accept a folder selection through a browser, check authorization, request metadata from Google Drive and group candidates for review. Keep provider-specific calls separate from comparison logic. The first scan is read-only. No hosting service, database or permanent storage of user files has been selected.

The desktop sections below describe the Python design. References to deferred cloud integration apply to desktop features. Web development can proceed independently. See the [paired workflow](docs/WORKFLOW_COMPARISON.md).

## 1. Introduction

This document defines the technical architecture, system components, design principles and integration strategies for FileIntelligence.

FileIntelligence is a modular Python-based desktop application designed to provide intelligent file management, duplicate detection, storage analysis and safe file operations.

The system is designed to support incremental development, future expansion and independent module integration while maintaining a consistent user experience.

## 2. Architecture Objectives

The architecture is designed to achieve the following objectives:

- Modularity and separation of concerns.
- Maintainable and reusable source code.
- Independent functional modules.
- Consistent application interface.
- Efficient file processing.
- Safe and controlled file operations.
- Offline functionality.
- Local authentication and account management.
- Persistent user sessions and operation recovery.
- Future cloud integration without major architectural changes.
- Professional software packaging and distribution.
- Incremental development and technical learning.

## 3. Architectural Pattern

### 3.1 Modular Monolith

FileIntelligence adopts a modular monolith architecture.

The software operates as a single desktop application while maintaining clearly separated internal components.

Each module is responsible for its own functionality and communicates with shared services through defined interfaces.

The architecture avoids unnecessary distributed infrastructure while allowing individual components to be improved or replaced independently.

### 3.2 Architectural Layers

| Layer | Responsibility |
|---|---|
| Presentation Layer | Graphical interface and user interaction |
| Application Layer | Navigation, workflows and module coordination |
| Domain Layer | Business rules and functional logic |
| Service Layer | Shared processing and system services |
| Persistence Layer | Database and local data storage |
| Infrastructure Layer | Operating system and external integrations |

Higher-level components should communicate with lower-level components through clearly defined interfaces.

Business logic should remain independent of the graphical interface and specific infrastructure implementations.

## 4. High-Level System Architecture

FileIntelligence consists of the following major components:

- Application Shell
- Functional Modules
- Shared Core Services
- Authentication Providers
- Persistence Layer
- Operating System Integration
- Software Distribution Infrastructure

The application shell provides access to functional modules.

Functional modules use shared core services to perform operations.

Shared services interact with local storage, databases and operating system resources through appropriate interfaces.

Future cloud services will be introduced as independent integrations.

## 5. Application Shell

### 5.1 Interface Architecture

FileIntelligence uses a single-window modular interface inspired by Single Page Application (SPA) navigation patterns.

The application shell remains active while the main workspace changes according to the selected module.

### 5.2 Interface Layout

The application interface consists of:

**Top Bar**

- Application name.
- Application version.
- Window controls.

**Left Sidebar**

- Dashboard.
- Duplicate Cleaner.
- Storage Analyzer.
- File Organizer.
- Activity History.
- Settings.

**Main Workspace**

- Displays the selected functional module.
- Handles module-specific interactions.
- Displays processing results and progress.
- Supports module-specific controls.

**Account Section**

Located at the bottom of the left sidebar.

- Guest status.
- Signed-in user information.
- Sign-in functionality.
- Sign-out functionality.
- Account management.

**Status Bar**

- Application status.
- Operation progress.
- System notifications.
- Relevant connection or storage information.

### 5.3 Module Navigation

Functional modules should be registered with the application shell through a consistent navigation mechanism.

Introducing a new module should not require significant modifications to existing modules.

## 6. Functional Modules

### 6.1 Dashboard

Provides an overview of the application, available functionality and relevant user information.

### 6.2 Duplicate Cleaner

The initial primary functional module.

Responsibilities include:

- Folder selection.
- Directory scanning.
- Duplicate file detection.
- Duplicate grouping.
- Scan progress reporting.
- Duplicate result filtering.
- File selection.
- Protected folder handling.
- Safe file deletion.
- Scan interruption and recovery.

### 6.3 Storage Analyzer

Planned future module.

Responsibilities may include:

- Storage consumption analysis.
- File type distribution.
- Directory size analysis.
- Large file identification.
- Storage optimization recommendations.

### 6.4 File Organizer

Planned future module.

Responsibilities may include:

- File classification.
- File organization.
- Bulk renaming.
- Controlled file movement.
- Organization rules.

### 6.5 Activity History

Provides access to retained user activity records.

Potential records include:

- Previous scan sessions.
- Scan results.
- File operations.
- Operation failures.
- Interrupted operations.

Persistent personal activity history is available to registered local users.

### 6.6 Settings

Provides application configuration and user preferences.

Settings may include:

- Appearance.
- Scan configuration.
- Protected directories.
- File operation preferences.
- Account settings.
- Software update preferences.

## 7. Shared Core Services

| Service | Responsibility |
|---|---|
| Scanner Service | Discover files and directories |
| Hashing Service | Calculate file content fingerprints |
| Duplicate Detection Service | Identify and group identical files |
| File Operation Service | Perform controlled file operations |
| Database Service | Manage persistent data |
| Authentication Service | Manage user authentication |
| Session Manager | Track and recover operation progress |
| Configuration Service | Manage application settings |
| Logging Service | Record application events and errors |
| Task Manager | Coordinate background operations |

Shared services must remain independent of individual graphical interface components.

Functional modules should reuse existing services instead of duplicating equivalent functionality.

## 8. Duplicate Detection Architecture

### 8.1 Detection Principles

Duplicate detection must be based on file content rather than filenames alone.

Files with identical names are not necessarily duplicates.

Files with different names may contain identical content.

### 8.2 Detection Pipeline

The proposed duplicate detection process consists of:

1. Discover files within selected directories.
2. Collect relevant file metadata.
3. Group files by identical file size.
4. Eliminate groups containing only one file.
5. Calculate partial hashes for remaining candidates.
6. Calculate full SHA-256 hashes for remaining candidates.
7. Group files with matching full hashes.
8. Perform byte-by-byte verification.
9. Generate confirmed duplicate groups.
10. Present results to the user.

Partial hashing is an optimization technique and must not be treated as definitive proof of identical content.

### 8.3 Performance Considerations

The detection engine should:

- Avoid unnecessary file reads.
- Process large files in manageable chunks.
- Minimize unnecessary memory consumption.
- Support large directory structures.
- Handle inaccessible files appropriately.
- Support cancellation and interruption.
- Avoid unnecessary repeated processing.

Performance improvements should be supported by measurable testing.

## 9. Authentication Architecture

### 9.1 Account Types

FileIntelligence supports the following account architecture:

- Guest account.
- Local account.
- Cloud account as a future extension.

### 9.2 Guest Access

Guest users can access core application functionality without creating an account.

Guest session information is temporary and is not retained as personal scan history after the application closes.

Guest users must begin a new scan when reopening the application.

Temporary operational data may be used internally during an active session.

### 9.3 Local Accounts

Local accounts are stored on the user's computer using SQLite.

Local authentication does not require an internet connection or external authentication provider.

Local account functionality includes:

- User registration.
- User sign-in.
- User sign-out.
- Password management.
- Personal preferences.
- Persistent scan history.
- Interrupted scan recovery.
- Personal file operation history.

Each registered user must have a unique user identifier.

The user identifier is the authoritative reference for account ownership and associated records.

Usernames must not be used as the primary relationship between database records.

### 9.4 Password Security

Passwords must not be stored in plain text.

Password storage must use a dedicated password hashing algorithm with unique salts.

Suitable algorithms include Argon2id and scrypt.

The final implementation will be selected during authentication development.

File hashing and password hashing must be treated as separate technical requirements.

### 9.5 Authentication Abstraction

Authentication functionality must be accessed through a defined authentication interface.

The initial implementation uses a local authentication provider.

Future cloud authentication providers may be integrated without replacing the application shell or core functional modules.

### 9.6 Authentication Boundaries

Local application authentication does not replace operating system security.

The application must respect existing operating system permissions.

Local accounts provide application-level identity and data separation but do not guarantee protection against users with direct access to the underlying database or administrative access to the computer.

### 9.7 Future Cloud Integration

Future cloud functionality may include:

- Online authentication.
- Account synchronization.
- Cross-device preferences.
- Account recovery.
- Software licensing.
- Premium functionality.
- Subscription management.

Cloud integration is outside the initial implementation scope.

No external cloud authentication provider is required during initial development.

User files and scan records must not be uploaded to external services without explicit authorization.

## 10. Session and State Management

### 10.1 Session Ownership

Every persistent scan session must be associated with an authenticated local user.

Guest sessions must not be retained as permanent personal history.

Session records must use unique session identifiers.

### 10.2 Persistent Scan Progress

Registered users can retain scan progress between application sessions.

The system should periodically save operation checkpoints.

Checkpoint information may include:

- Session identifier.
- User identifier.
- Selected directories.
- Scan configuration.
- Discovered files.
- Processed files.
- File metadata.
- Calculated hashes.
- Duplicate groups.
- Current operation status.
- Last successful checkpoint.
- Error information.

### 10.3 Session Recovery

When a registered user signs in, the application should identify recoverable interrupted sessions.

The user should be able to:

- Resume an interrupted scan.
- View previous scan results.
- Start a new scan.
- Cancel or discard an incomplete session.

Recovery must begin from the last successfully committed checkpoint.

Uncommitted operations may require reprocessing.

### 10.4 File State Validation

Files may change between application sessions.

Before reusing previous scan information, the application must validate relevant file records.

The recovery process must account for:

- Modified files.
- Renamed files.
- Deleted files.
- Newly created files.
- Moved files.
- Inaccessible directories.
- Disconnected external storage devices.

File metadata may be used to identify records requiring reprocessing.

Previously calculated hashes must not be treated as permanently valid.

Files must be appropriately revalidated before destructive operations.

### 10.5 Session States

| State | Description |
|---|---|
| Created | Session initialized |
| Running | Operation currently processing |
| Paused | Operation temporarily suspended |
| Interrupted | Operation stopped unexpectedly or closed before completion |
| Completed | Operation successfully completed |
| Cancelled | Operation intentionally terminated |
| Failed | Operation encountered an unrecoverable error |

Session transitions must be controlled and recorded consistently.

### 10.6 Checkpoint Reliability

Persistent checkpoints should be written using appropriate database transactions.

A checkpoint must not indicate successful completion of an operation that has not been committed.

Checkpoint frequency and recovery granularity will be determined during implementation and performance testing.

## 11. Database Architecture

### 11.1 Database Technology

SQLite is the selected initial database technology.

The database operates locally without requiring a separate database server.

The persistence layer must provide controlled access to application records.

### 11.2 Proposed Database Entities

| Entity | Responsibility |
|---|---|
| users | Local account information |
| user_preferences | Personal application settings |
| scan_sessions | Scan operation records |
| scan_folders | Selected scan directories |
| scan_files | Discovered file records and processing information |
| duplicate_groups | Identified duplicate groups |
| duplicate_group_members | Files associated with duplicate groups |
| file_operations | File operation history |
| schema_version | Database schema version information |

These entities represent the proposed logical database structure.

The final schema, relationships, constraints and indexes will be defined during database development.

### 11.3 Database Principles

- Use unique primary identifiers.
- Maintain appropriate foreign key relationships.
- Separate account ownership from display information.
- Use parameterized database queries.
- Apply database transactions where necessary.
- Maintain data integrity.
- Support database schema versioning.
- Introduce schema migrations when required.
- Avoid unnecessary duplication of stored information.

### 11.4 Local Data Storage

Runtime databases, logs and user preferences must be stored in an appropriate operating system application data directory.

Runtime data must remain separate from installed application files.

Software updates must not unintentionally overwrite user records.

Local databases containing personal information must not be committed to the public repository.

## 12. Background Processing Architecture

### 12.1 Main Thread

The main application thread is responsible for:

- Graphical interface rendering.
- User interaction.
- Navigation.
- Interface updates.
- Progress display.

### 12.2 Worker Threads

Background workers are responsible for time-consuming operations, including:

- Directory scanning.
- File hashing.
- Duplicate verification.
- File operations.
- Appropriate database processing.

### 12.3 Communication

Background workers should communicate progress, results and errors through a controlled communication mechanism.

Thread-safe queues may be used to transfer messages to the main application thread.

Background workers must not directly manipulate graphical interface components.

Database connections must be managed appropriately for concurrent operations.

### 12.4 Task Control

Background operations should support:

- Progress reporting.
- Cooperative cancellation.
- Pause and resume where practical.
- Error reporting.
- Controlled shutdown.
- Persistent checkpointing for authenticated users.

Background processing improves interface responsiveness but does not guarantee that operating system or external storage operations will never stall.

## 13. File Safety Architecture

FileIntelligence must prioritize the protection of user files.

### 13.1 Non-Destructive Scanning

Scanning and duplicate detection must not modify or delete scanned files.

### 13.2 Protected Files and Directories

The application must support protected directory rules.

Protected files must not be selected for destructive operations.

### 13.3 Controlled Deletion

File deletion must require explicit user confirmation.

Before deletion, the application must:

- Verify that the target file still exists.
- Validate relevant duplicate information.
- Check protected directory rules.
- Ensure that the operation does not unintentionally remove every copy in a duplicate group.
- Report operation failures.

Recoverable deletion should be preferred where supported.

Permanent deletion must be clearly distinguished from recoverable deletion.

### 13.4 Operating System Integration

Operating-system-specific file operations must be isolated from the core application.

Windows Recycle Bin integration will be evaluated during development.

External storage devices may behave differently from internal storage devices.

The application must not silently substitute permanent deletion when recoverable deletion fails.

## 14. Technology Stack

| Component | Selected Technology |
|---|---|
| Programming language | Python |
| Graphical interface | CustomTkinter |
| Local database | SQLite |
| File hashing | SHA-256 |
| Password hashing | Argon2id or scrypt, pending evaluation |
| Background processing | Python threading and queues |
| Version control | Git |
| Repository hosting | GitHub |
| Application packaging | PyInstaller |
| Windows installer | Inno Setup |
| Software distribution | GitHub Releases |
| Distribution website | Google Sites |
| Automated testing | To be determined |
| Continuous integration | GitHub Actions, planned |
| Cloud authentication | Future implementation |

Technology selections represent the initial architectural direction and may be revised based on implementation requirements and testing evidence.

## 15. Proposed Repository Structure

Both application roots now exist. The deeper src package and installer remain proposals.

| Location | Responsibility |
|---|---|
| Repository root | README, AGENTS, ARCHITECTURE, PROJECT_STATUS, ROADMAP, license, ignore rules and shared workflows |
| `docs/` | Cross-application feature and workflow comparisons |
| `desktop/python/` | Python entry point, dependencies, tests, assets, installer and scripts |
| `desktop/python/src/fileintelligence/` | Proposed desktop package with app, UI, modules, core, auth, database, platform and utilities |
| `web/laravel/` | Laravel project with Composer dependencies, routes, application code, views, configuration, migrations and tests |

Current desktop modules sit beside main.py with the window in ui/main_window.py. See [setup and validation](docs/RUN_PROTOTYPES.md).

Directories and files should be introduced when required rather than creating unnecessary empty components.

The repository structure may evolve as the application develops.

## 16. Software Packaging and Installation

### 16.1 Application Packaging

PyInstaller is the proposed application packaging technology.

The packaged application should run without requiring users to install Python manually.

Required dependencies and application resources must be included in the distribution.

### 16.2 Windows Installer

Inno Setup is the proposed Windows installer technology.

The installation wizard should provide:

1. Welcome screen.
2. License agreement.
3. Installation location selection.
4. Installation configuration.
5. Installation progress.
6. Completion screen.
7. Optional application launch.

The installer should support:

- Desktop shortcuts.
- Windows Start menu entries.
- Application version information.
- Uninstallation.
- Future software upgrades.

### 16.3 User Data Preservation

Installation and software upgrades must preserve existing user data unless the user explicitly requests its removal.

Uninstallation should distinguish between application files and retained personal application data.

### 16.4 Platform Support

Windows is the initial supported operating system.

Core application services should remain platform-independent wherever practical.

Linux and macOS support may be evaluated in future development phases.

## 17. Software Distribution Architecture

### 17.1 GitHub Repository

The public GitHub repository serves as the authoritative source code repository.

It maintains:

- Source code.
- Technical documentation.
- Development history.
- Issue tracking.
- Release information.

### 17.2 GitHub Releases

Packaged installers will be distributed through GitHub Releases.

Each release should include:

- Version number.
- Installer file.
- Release notes.
- Known limitations.
- Relevant installation requirements.
- Installer checksum where practical.

### 17.3 Google Sites

Google Sites will serve as the public software catalogue and download website.

The website may include:

- Software introduction.
- Feature descriptions.
- Application screenshots.
- Current version information.
- Download links.
- Installation instructions.
- Support information.

Download links should reference the appropriate published software release.

### 17.4 Software Updates

Software update functionality is planned for a future development phase.

The initial release may rely on manual installation of newer versions.

Future automated update mechanisms must validate release integrity and preserve existing user data.

## 18. Testing Architecture

Testing should be performed at multiple levels.

| Test Type | Purpose |
|---|---|
| Unit testing | Validate individual components |
| Integration testing | Validate interactions between components |
| System testing | Validate complete application workflows |
| Regression testing | Detect unintended changes |
| Performance testing | Evaluate scanning efficiency |
| Recovery testing | Validate interrupted session recovery |
| Security testing | Validate authentication and data protection |
| Installation testing | Validate installation and uninstallation |
| Manual testing | Validate user experience |

Destructive file operation tests must use temporary or synthetic test files.

Testing must include appropriate failure scenarios.

Test results and known limitations must be documented accurately.

## 19. Development and Deployment Workflow

The proposed development workflow consists of:

1. Define requirements.
2. Discuss technical design.
3. Approve significant architectural decisions.
4. Create an appropriate development branch.
5. Implement functionality.
6. Perform testing.
7. Review source code.
8. Update documentation.
9. Merge approved changes.
10. Build the application.
11. Create the installer.
12. Validate the packaged software.
13. Publish a GitHub release.
14. Update the public download website.

Automated build and release workflows may be introduced after the manual development and packaging processes are understood.

## 20. Security and Privacy

FileIntelligence follows a local-first architecture.

Initial application functionality does not require an external cloud service.

The application must:

- Protect account credentials.
- Respect operating system permissions.
- Avoid unauthorized file operations.
- Prevent unnecessary exposure of personal information.
- Separate application records by account where applicable.
- Avoid uploading user files without authorization.
- Handle sensitive logs appropriately.
- Exclude confidential runtime data from version control.

Future external integrations must undergo appropriate security and privacy evaluation.

## 21. Initial Implementation Scope

The initial development scope includes:

- Python application foundation.
- Modular application architecture.
- Single-window graphical interface.
- Duplicate detection engine.
- Local database.
- Guest access.
- Local authentication.
- Personal scan history.
- Persistent scan checkpoints.
- Interrupted scan recovery.
- Safe file operations.
- Software testing.
- Windows application packaging.
- Windows installer.
- GitHub release distribution.

The implementation will be divided into incremental development phases.

Not all components are required to be implemented simultaneously.

## 22. Future Expansion

Potential future capabilities include:

- Storage Analyzer.
- File Organizer.
- Advanced reporting.
- Cloud authentication.
- Cross-device synchronization.
- Software licensing.
- Subscription management.
- Premium modules.
- Automated software updates.
- Additional operating system support.

Future functionality must be introduced through appropriate architectural interfaces without unnecessarily modifying stable core functionality.

## 23. Architecture Governance

This document represents the agreed architectural direction for FileIntelligence.

Significant architectural changes must be discussed and documented before implementation.

Implementation-specific decisions that have not yet been finalized must be evaluated during the relevant development phase.

The architecture must remain aligned with actual implementation progress.

Planned capabilities must not be represented as completed functionality.

---

This architecture is a living technical document and will evolve throughout the development of FileIntelligence.
