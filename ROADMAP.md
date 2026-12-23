# FileIntelligence — Development Roadmap

## Prototype checkpoint

The V3 import and the first Laravel workflow are available for side-by-side testing. Steps 2–4 used the saved V3 copy. Compare it with any newer Windows source before retiring local files. Steps 5–10 have prototype coverage, with real Drive authorization and device testing still pending. Keep Step 11 cloud changes disabled until the safety review. [Latest evidence](PROJECT_STATUS.md#15-immediate-next-actions) takes precedence over historical phase descriptions below.

## Shared project sequence

These steps coordinate the two applications. The numbered phases below remain the detailed Python desktop plan. Step 1 does not complete desktop Phase 1. The web track can start after the repository layout is verified.

| Step | Work | Evidence needed to finish |
|---|---|---|
| 1 | Review the repository and record agreements | Baseline commit, gaps and next actions in [project status](PROJECT_STATUS.md) |
| 2 | Confirm architecture and prototype source | Identify the authoritative local copy or commit and review the proposed paths |
| 3–4 | Organize the repository and verify Python | Compare startup and a read-only scan before and after moving files |
| 5–6 | Initialize Laravel and learn its structure | Run locally and trace a request from a route to a view |
| 7 | Build the dashboard | Test empty, sample and error states on desktop and phone |
| 8–9 | Authorize and connect Google Drive | List a test folder across pages and handle revoked access |
| 10 | Detect cloud duplicates | Pass the [shared scan exercise](docs/WORKFLOW_COMPARISON.md) without modifying files |
| 11 | Plan and test cloud file management | Confirm scope, permissions, selection, cancellation and recovery with disposable files before enabling changes |
| 12 | Compare both implementations | Link code and observed results in both comparison documents |
| 13 | Deploy the web application | Choose hosting and verify access, configuration and rollback in staging |

## 1. Introduction

This document defines the development phases, priorities, dependencies, learning objectives and completion criteria for FileIntelligence.

The roadmap follows an incremental development approach in which individual components are designed, implemented, tested and documented before being integrated into the complete application.

FileIntelligence serves two primary purposes:

- Development of a functional and professionally distributed file management application.
- Practical learning and demonstration of software engineering competencies.

The roadmap must remain aligned with ARCHITECTURE.md, PROJECT_STATUS.md and AGENTS.md.

## 2. Development Strategy

### 2.1 Incremental Development

Development will proceed through clearly defined phases.

Each phase should produce a meaningful and verifiable outcome.

Components should be introduced when required rather than implementing unnecessary functionality in advance.

### 2.2 Learning-Oriented Development

The project owner should actively participate in development and understand the purpose of each major component.

Development activities should provide opportunities to understand:

- Programming concepts.
- Software architecture.
- Database management.
- Algorithm design.
- Graphical interface development.
- Authentication and security.
- Background processing.
- Software testing.
- Version control.
- Software packaging.
- Release management.

AI assistance should support learning, implementation, troubleshooting and technical review without unnecessarily replacing the project owner's participation.

### 2.3 Development Priorities

Development priorities are classified as:

| Priority | Description |
|---|---|
| P0 | Essential foundation, safety or release requirement |
| P1 | Required initial product functionality |
| P2 | Enhancement or quality improvement |
| P3 | Future expansion |

### 2.4 Phase Completion Policy

A phase is considered complete when:

- Applicable requirements have been implemented.
- Relevant functionality has been tested.
- Known issues have been documented.
- Source code has been reviewed.
- Relevant documentation has been updated.
- Completion criteria have been satisfied.
- The project owner has approved progression.

Writing source code alone does not constitute phase completion.

## 3. Roadmap Overview

| Phase | Description | Priority | Status |
|---|---|---|---|
| 0 | Project Initialization | P0 | In progress |
| 1 | Development Environment and Foundation | P0 | Planned |
| 2 | Core File Scanning and Duplicate Detection | P0 | Planned |
| 3 | Application Shell and Graphical Interface | P1 | Planned |
| 4 | Database and Persistence | P1 | Planned |
| 5 | Local Authentication | P1 | Planned |
| 6 | Persistent Sessions and Recovery | P1 | Planned |
| 7 | Safe File Management | P0 | Planned |
| 8 | Integration, Testing and Validation | P0 | Planned |
| 9 | Application Packaging and Installation | P1 | Planned |
| 10 | Public Release and Portfolio Presentation | P1 | Planned |
| 11 | Future Expansion | P3 | Deferred |

## 4. Phase 0 — Project Initialization

### Objective

Establish the project identity, documentation, development guidelines and architectural direction.

### Development Tasks

- [ ] Verify public GitHub repository.
- [ ] Verify MIT license.
- [ ] Verify Python .gitignore configuration.
- [ ] Complete README.md.
- [ ] Complete AGENTS.md.
- [ ] Complete ARCHITECTURE.md.
- [ ] Complete PROJECT_STATUS.md.
- [ ] Complete ROADMAP.md.
- [ ] Review documentation consistency.
- [ ] Approve initial development direction.

### Learning Objectives

- GitHub repository management.
- Markdown documentation.
- Software architecture fundamentals.
- Project planning.
- Development governance.
- Open-source software licensing.

### Deliverables

- Public GitHub repository.
- Initial project documentation.
- Approved architectural direction.
- Initial development roadmap.

### Completion Criteria

All initial documentation is available in the repository and the project owner has approved the development direction.

### Dependencies

None.

## 5. Phase 1 — Development Environment and Foundation

### Objective

Establish a reproducible local development environment and the initial Python application structure.

### Development Tasks

- [ ] Verify Python installation.
- [ ] Verify Git installation.
- [ ] Configure Git identity.
- [ ] Select and configure a source code editor.
- [ ] Clone the GitHub repository.
- [ ] Understand local and remote repository relationships.
- [ ] Create a Python virtual environment.
- [ ] Establish dependency management.
- [ ] Select an automated testing framework.
- [ ] Establish the initial source code structure.
- [ ] Create the application entry point.
- [ ] Introduce basic application configuration.
- [ ] Introduce basic logging.
- [ ] Create the first automated test.
- [ ] Validate the development branch workflow.
- [ ] Commit and push the initial application foundation.

### Learning Objectives

- Python execution.
- Command-line operations.
- Git clone, status, add, commit, push and pull.
- Branch management.
- Python virtual environments.
- Package installation.
- Python imports and modules.
- Application entry points.
- Basic automated testing.

### Deliverables

- Working local development environment.
- Initial Python project structure.
- Executable application entry point.
- Initial automated test.
- Documented environment setup instructions.

### Completion Criteria

The project can be cloned, configured, executed and tested using documented instructions.

### Dependencies

Phase 0.

## 6. Phase 2 — Core File Scanning and Duplicate Detection

### Objective

Develop a reliable duplicate detection engine independently of the graphical interface.

### Stage 2.1 — File Discovery

- [ ] Accept directory paths.
- [ ] Discover files and subdirectories.
- [ ] Collect file metadata.
- [ ] Handle inaccessible directories.
- [ ] Handle invalid paths.
- [ ] Handle symbolic links and directory junctions safely.
- [ ] Avoid recursive directory loops.
- [ ] Report discovered file counts.

### Stage 2.2 — File Size Grouping

- [ ] Group files by identical size.
- [ ] Identify potential duplicate candidates.
- [ ] Eliminate unnecessary hashing operations.
- [ ] Handle empty files appropriately.

### Stage 2.3 — Hashing Engine

- [ ] Understand file hashing.
- [ ] Implement chunk-based file reading.
- [ ] Implement partial hashing.
- [ ] Implement full SHA-256 hashing.
- [ ] Handle file read errors.
- [ ] Handle files modified during processing.

### Stage 2.4 — Duplicate Verification

- [ ] Group matching file hashes.
- [ ] Implement byte-by-byte verification.
- [ ] Generate confirmed duplicate groups.
- [ ] Calculate potentially recoverable storage.
- [ ] Distinguish separate files from multiple references to the same underlying file where practical.

### Stage 2.5 — Core Engine Validation

- [ ] Create synthetic duplicate files.
- [ ] Test identical content with different filenames.
- [ ] Test identical filenames with different content.
- [ ] Test identical file sizes with different content.
- [ ] Test empty files.
- [ ] Test large files.
- [ ] Test inaccessible files.
- [ ] Test nested directories.
- [ ] Test overlapping scan locations.
- [ ] Establish initial performance measurements.

### Learning Objectives

- Python file system operations.
- Data structures.
- Functions and classes.
- File metadata.
- Hashing algorithms.
- Algorithm optimization.
- Exception handling.
- Memory-efficient processing.
- Automated testing.

### Deliverables

- Independent file scanner.
- Hashing service.
- Duplicate detection service.
- Verified duplicate grouping.
- Command-line demonstration or development test harness.
- Automated test coverage for core detection logic.

### Completion Criteria

The core engine reliably identifies duplicate files in controlled test environments without modifying scanned files.

### Dependencies

Phase 1.

## 7. Phase 3 — Application Shell and Graphical Interface

### Objective

Develop the single-window modular application interface and integrate the duplicate detection engine.

### Stage 3.1 — Application Shell

- [ ] Install and configure CustomTkinter.
- [ ] Create the main application window.
- [ ] Establish application appearance.
- [ ] Create the persistent navigation sidebar.
- [ ] Create the dynamic main workspace.
- [ ] Create the bottom-left account section.
- [ ] Create the application status bar.
- [ ] Display application version information.

### Stage 3.2 — Module Navigation

- [ ] Establish module registration.
- [ ] Create navigation controls.
- [ ] Create the Dashboard workspace.
- [ ] Create the Duplicate Cleaner workspace.
- [ ] Create the Settings workspace.
- [ ] Prepare navigation support for future modules.

Future modules must be clearly identified as unavailable until implemented.

### Stage 3.3 — Duplicate Cleaner Interface

- [ ] Implement folder selection.
- [ ] Support multiple scan locations.
- [ ] Display selected directories.
- [ ] Implement scan initiation.
- [ ] Display scan progress.
- [ ] Display duplicate groups.
- [ ] Display file information.
- [ ] Display potentially recoverable storage.
- [ ] Display scan errors.

### Stage 3.4 — Background Processing

- [ ] Establish background worker architecture.
- [ ] Implement thread-safe communication.
- [ ] Integrate background scanning.
- [ ] Implement progress reporting.
- [ ] Implement cooperative cancellation.
- [ ] Implement pause and resume during active sessions where practical.
- [ ] Handle application shutdown during active operations.

### Learning Objectives

- Desktop graphical interface development.
- Event-driven programming.
- Interface layout management.
- Modular navigation.
- Separation of presentation and business logic.
- Multithreading.
- Thread-safe queues.
- Application state management.

### Deliverables

- Working application shell.
- Modular sidebar navigation.
- Functional Duplicate Cleaner interface.
- Responsive background scanning.
- Visual duplicate detection results.

### Completion Criteria

A user can launch FileIntelligence, select folders, initiate a scan and view duplicate results through the graphical interface.

The interface remains responsive during normal background processing.

### Dependencies

Phase 2.

## 8. Phase 4 — Database and Persistence

### Objective

Establish the local database infrastructure required for accounts, application records and persistent sessions.

### Development Tasks

- [ ] Understand relational database fundamentals.
- [ ] Design the initial entity relationship diagram.
- [ ] Define database entities.
- [ ] Define primary and foreign keys.
- [ ] Establish the application data directory.
- [ ] Initialize the SQLite database.
- [ ] Establish database access interfaces.
- [ ] Implement parameterized queries.
- [ ] Implement database transactions.
- [ ] Enable and validate foreign key enforcement.
- [ ] Introduce database schema versioning.
- [ ] Establish migration procedures.
- [ ] Implement database error handling.
- [ ] Test database initialization and persistence.

### Initial Database Entities

- users
- user_preferences
- scan_sessions
- scan_folders
- scan_files
- duplicate_groups
- duplicate_group_members
- file_operations
- schema_version

The final database schema will be established incrementally according to implementation requirements.

### Learning Objectives

- SQL fundamentals.
- Relational database design.
- Entity relationship diagrams.
- Primary and foreign keys.
- Database normalization.
- Database transactions.
- Data integrity.
- Database migrations.
- Persistence abstraction.

### Deliverables

- Local SQLite database.
- Initial database schema.
- Database access layer.
- Schema initialization and versioning.
- Database tests.

### Completion Criteria

The application can initialize, access and maintain its local database without compromising data integrity.

### Dependencies

Phase 3.

## 9. Phase 5 — Local Authentication

### Objective

Implement offline account management and application-level user identity.

### Stage 5.1 — Authentication Foundation

- [ ] Define authentication interfaces.
- [ ] Implement the local authentication provider.
- [ ] Establish unique user identifiers.
- [ ] Define account validation rules.
- [ ] Select a dedicated password hashing algorithm.
- [ ] Implement secure password storage.
- [ ] Establish account ownership rules.

### Stage 5.2 — Account Interface

- [ ] Implement guest access.
- [ ] Create the registration interface.
- [ ] Create the sign-in interface.
- [ ] Implement sign-out functionality.
- [ ] Display the active account.
- [ ] Implement password changes.
- [ ] Implement appropriate authentication error messages.

### Stage 5.3 — Account State

- [ ] Establish authenticated application sessions.
- [ ] Implement user-specific preferences.
- [ ] Prevent unauthorized access to other account records through the application.
- [ ] Define account switching behavior.
- [ ] Define sign-out behavior during active operations.

### Stage 5.4 — Authentication Validation

- [ ] Test successful registration.
- [ ] Test duplicate username handling.
- [ ] Test valid credentials.
- [ ] Test invalid credentials.
- [ ] Test password changes.
- [ ] Test sign-out.
- [ ] Test guest access.
- [ ] Test account-level data separation.
- [ ] Verify that plaintext passwords are not stored.

### Learning Objectives

- Authentication and authorization.
- Password hashing and salting.
- Account identity.
- Session management.
- Input validation.
- Database relationships.
- Security fundamentals.
- Provider abstraction.

### Deliverables

- Offline local account system.
- Guest access.
- Registration and authentication interfaces.
- Account-specific application state.
- Authentication test coverage.

### Completion Criteria

Users can register, sign in and sign out without internet access.

Guest users retain access to core functionality.

Account records are appropriately separated within the application.

### Dependencies

Phase 4.

## 10. Phase 6 — Persistent Sessions and Recovery

### Objective

Enable authenticated users to retain scan history and recover interrupted operations.

### Stage 6.1 — Session Management

- [ ] Establish unique scan session identifiers.
- [ ] Associate persistent sessions with user identifiers.
- [ ] Implement scan session states.
- [ ] Store selected scan directories.
- [ ] Store relevant scan configuration.
- [ ] Store discovered file records.
- [ ] Store processing status.
- [ ] Store duplicate detection results.

### Stage 6.2 — Checkpointing

- [ ] Define checkpoint granularity.
- [ ] Define checkpoint frequency.
- [ ] Implement transactional checkpoints.
- [ ] Record successfully processed files.
- [ ] Preserve relevant hashing results.
- [ ] Handle incomplete database transactions.
- [ ] Handle controlled application shutdown.

### Stage 6.3 — Session Recovery

- [ ] Detect interrupted sessions.
- [ ] Display recoverable sessions.
- [ ] Implement scan resumption.
- [ ] Validate previously processed files.
- [ ] Detect newly added files.
- [ ] Detect modified files.
- [ ] Detect deleted files.
- [ ] Handle renamed or moved files where practical.
- [ ] Handle disconnected external storage.
- [ ] Allow users to discard incomplete sessions.

### Stage 6.4 — Activity History

- [ ] Create the Activity History workspace.
- [ ] Display previous scan sessions.
- [ ] Display completed scan results.
- [ ] Display interrupted operations.
- [ ] Display operation timestamps.
- [ ] Support appropriate history filtering.
- [ ] Allow users to remove retained scan history.

### Stage 6.5 — Guest Session Management

- [ ] Support temporary guest scan sessions.
- [ ] Prevent permanent guest scan history.
- [ ] Clear temporary guest session information appropriately.
- [ ] Verify that guests start fresh after reopening the application.

### Stage 6.6 — Recovery Validation

- [ ] Test controlled application closure.
- [ ] Test unexpected application termination.
- [ ] Test interrupted hashing.
- [ ] Test modified files between sessions.
- [ ] Test deleted files between sessions.
- [ ] Test newly added files between sessions.
- [ ] Test external storage disconnection.
- [ ] Test recovery under different local accounts.
- [ ] Test guest session cleanup.

### Learning Objectives

- Persistent application state.
- Checkpointing.
- Database transaction reliability.
- State machines.
- Crash recovery.
- File state reconciliation.
- Data ownership.
- Session lifecycle management.

### Deliverables

- Persistent user scan history.
- Automatic checkpointing.
- Interrupted scan recovery.
- Account-specific Activity History.
- Temporary guest session management.

### Completion Criteria

An authenticated user can interrupt a scan, close the application, reopen it, sign in and resume from the last valid checkpoint.

Previously processed records must be appropriately revalidated.

Guest users must begin a new scan after reopening the application.

### Dependencies

Phases 2, 3, 4 and 5.

## 11. Phase 7 — Safe File Management

### Objective

Enable controlled file management without exposing users to unnecessary data loss.

### Stage 7.1 — File Selection

- [ ] Implement individual file selection.
- [ ] Implement multiple file selection.
- [ ] Implement group-based selection.
- [ ] Implement select-all and deselect-all controls.
- [ ] Display selected file counts.
- [ ] Display selected storage size.
- [ ] Support selection based on file modification dates.
- [ ] Ensure selection rules preserve an appropriate duplicate copy.

### Stage 7.2 — File Protection

- [ ] Implement protected directory rules.
- [ ] Implement essential default safety restrictions.
- [ ] Validate protected paths.
- [ ] Prevent destructive operations on protected files.
- [ ] Revalidate file contents before deletion.
- [ ] Prevent unintended deletion of every copy in a duplicate group.

### Stage 7.3 — File Operations

- [ ] Define operating system file operation interfaces.
- [ ] Evaluate Windows Recycle Bin integration.
- [ ] Implement recoverable deletion where supported.
- [ ] Implement explicit deletion confirmation.
- [ ] Handle unsupported recoverable deletion.
- [ ] Handle permission errors.
- [ ] Handle external storage operation failures.
- [ ] Handle files modified after scanning.
- [ ] Display operation progress.
- [ ] Display successful and failed operations.

Permanent deletion must not occur automatically when recoverable deletion fails.

### Stage 7.4 — Operation History

- [ ] Record authenticated user file operations.
- [ ] Associate operation records with user identifiers.
- [ ] Record operation results.
- [ ] Update affected scan records.
- [ ] Refresh duplicate groups after successful operations.

### Stage 7.5 — File Safety Validation

- [ ] Test protected directories.
- [ ] Test deletion confirmation.
- [ ] Test preservation of duplicate copies.
- [ ] Test recoverable deletion.
- [ ] Test inaccessible files.
- [ ] Test files modified after scanning.
- [ ] Test external storage behavior.
- [ ] Test partial operation failures.
- [ ] Verify operation history accuracy.

All destructive operation tests must use temporary or synthetic test files.

### Learning Objectives

- Operating system integration.
- File system permissions.
- Defensive programming.
- Destructive operation safeguards.
- Error recovery.
- Audit records.
- Platform-specific abstraction.

### Deliverables

- Duplicate file selection controls.
- Protected directory management.
- Controlled file deletion.
- File operation history.
- File safety validation evidence.

### Completion Criteria

Users can safely select and remove duplicate files through controlled operations.

The application protects designated files, reports failures accurately and prevents unintended removal of all duplicate copies.

### Dependencies

Phases 2, 3, 4 and 6.

## 12. Phase 8 — Integration, Testing and Validation

### Objective

Validate the complete initial application before packaging and public distribution.

### Stage 8.1 — Functional Integration

- [ ] Validate application startup.
- [ ] Validate module navigation.
- [ ] Validate guest workflows.
- [ ] Validate local account workflows.
- [ ] Validate duplicate detection.
- [ ] Validate session recovery.
- [ ] Validate Activity History.
- [ ] Validate file management.
- [ ] Validate application settings.
- [ ] Validate controlled shutdown.

### Stage 8.2 — Performance Testing

- [ ] Establish reproducible test datasets.
- [ ] Test small directory collections.
- [ ] Test medium directory collections.
- [ ] Test large directory collections.
- [ ] Test large individual files.
- [ ] Measure scan duration.
- [ ] Measure hashing performance.
- [ ] Evaluate memory consumption.
- [ ] Evaluate interface responsiveness.
- [ ] Evaluate database checkpoint overhead.
- [ ] Compare performance improvements against recorded baselines.

### Stage 8.3 — Reliability Testing

- [ ] Test unexpected application termination.
- [ ] Test interrupted operations.
- [ ] Test database transaction failures.
- [ ] Test inaccessible directories.
- [ ] Test insufficient permissions.
- [ ] Test external storage disconnection.
- [ ] Test file changes during scanning.
- [ ] Test repeated scan operations.
- [ ] Test application restart and recovery.

### Stage 8.4 — Security and Privacy Review

- [ ] Review password storage.
- [ ] Review database queries.
- [ ] Review account-level record access.
- [ ] Review file operation safeguards.
- [ ] Review application logs.
- [ ] Review runtime data storage.
- [ ] Verify repository exclusions.
- [ ] Review third-party dependencies.
- [ ] Verify that no unauthorized external data transfers occur.

### Stage 8.5 — Release Preparation

- [ ] Review source code.
- [ ] Resolve release-blocking defects.
- [ ] Perform regression testing.
- [ ] Document known limitations.
- [ ] Update technical documentation.
- [ ] Update PROJECT_STATUS.md.
- [ ] Obtain project owner approval.

### Learning Objectives

- Unit testing.
- Integration testing.
- System testing.
- Regression testing.
- Performance measurement.
- Debugging.
- Security review.
- Quality assurance.
- Acceptance testing.

### Deliverables

- Integrated initial application.
- Automated test suite.
- Manual test records.
- Performance measurements.
- Known issue register.
- Release readiness assessment.

### Completion Criteria

All essential initial release workflows pass applicable tests.

No unresolved release-blocking defects remain.

Known limitations are documented and accepted.

### Dependencies

Phases 1 through 7.

## 13. Phase 9 — Application Packaging and Installation

### Objective

Convert the Python application into a professionally installable Windows desktop application.

### Stage 9.1 — Application Packaging

- [ ] Understand executable packaging.
- [ ] Install and configure PyInstaller.
- [ ] Define the application entry point.
- [ ] Include required dependencies.
- [ ] Include application assets.
- [ ] Include application version information.
- [ ] Generate the packaged application.
- [ ] Test execution without a separate Python installation.

### Stage 9.2 — Windows Installer

- [ ] Install and configure Inno Setup.
- [ ] Create the installer configuration.
- [ ] Configure the welcome screen.
- [ ] Include the software license.
- [ ] Configure installation location selection.
- [ ] Configure desktop shortcuts.
- [ ] Configure Start menu entries.
- [ ] Configure application version information.
- [ ] Configure uninstallation.
- [ ] Configure optional application launch.
- [ ] Generate the Windows setup executable.

### Stage 9.3 — Installation Validation

- [ ] Test installation on a clean Windows environment.
- [ ] Test application launch after installation.
- [ ] Test installation without Python installed.
- [ ] Test local database initialization.
- [ ] Test guest functionality.
- [ ] Test local authentication.
- [ ] Test duplicate detection.
- [ ] Test interrupted scan recovery.
- [ ] Test application upgrades.
- [ ] Test user data preservation.
- [ ] Test uninstallation.
- [ ] Evaluate installer security warnings.
- [ ] Document installer signing limitations.

### Learning Objectives

- Application packaging.
- Executable generation.
- Dependency bundling.
- Windows installation architecture.
- Application data directories.
- Installer configuration.
- Software upgrades.
- Uninstallation.
- Software distribution security.

### Deliverables

- Standalone Windows application.
- Windows setup executable.
- Installer configuration.
- Installation instructions.
- Installation test records.

### Completion Criteria

A user can install, launch and uninstall FileIntelligence on a supported Windows computer without manually installing Python.

Software upgrades must preserve existing user data.

### Dependencies

Phase 8.

## 14. Phase 10 — Public Release and Portfolio Presentation

### Objective

Publish the first downloadable version of FileIntelligence and present the project as a professional software development portfolio.

### Stage 10.1 — Release Management

- [ ] Establish application versioning.
- [ ] Select the initial release version.
- [ ] Create the appropriate Git tag.
- [ ] Prepare release notes.
- [ ] Document supported operating systems.
- [ ] Document installation requirements.
- [ ] Document known limitations.
- [ ] Generate an installer checksum.
- [ ] Publish the GitHub release.
- [ ] Upload the Windows installer.

### Stage 10.2 — Google Sites Distribution

- [ ] Create the FileIntelligence software page.
- [ ] Publish the application description.
- [ ] Publish application screenshots.
- [ ] Publish supported functionality.
- [ ] Display the current version.
- [ ] Provide installation instructions.
- [ ] Add the download button.
- [ ] Connect the download button to GitHub Releases.
- [ ] Verify the public download workflow.

### Stage 10.3 — Portfolio Presentation

- [ ] Update README.md.
- [ ] Include application screenshots.
- [ ] Include installation instructions.
- [ ] Include usage instructions.
- [ ] Include architecture documentation links.
- [ ] Include testing information.
- [ ] Include release information.
- [ ] Describe technical challenges and solutions.
- [ ] Describe individual development contributions.
- [ ] Describe AI-assisted development transparently.
- [ ] Prepare a concise project demonstration.

### Stage 10.4 — Public Release Validation

- [ ] Test the public website.
- [ ] Test the installer download.
- [ ] Verify the published installer checksum.
- [ ] Test installation using the downloaded installer.
- [ ] Verify the published version information.
- [ ] Verify public documentation accuracy.
- [ ] Establish a method for reporting issues.

### Learning Objectives

- Software versioning.
- Git tags.
- Release management.
- Public software distribution.
- Technical communication.
- Product documentation.
- Portfolio presentation.
- User feedback management.

### Deliverables

- Published GitHub release.
- Downloadable Windows installer.
- Public Google Sites software page.
- Updated project documentation.
- Professional portfolio presentation.

### Completion Criteria

A user can visit the public website, download FileIntelligence, install it and use the supported initial functionality.

The public repository accurately represents the application's capabilities, architecture and development history.

### Dependencies

Phase 9.

## 15. Phase 11 — Future Expansion

### Objective

Extend FileIntelligence after establishing a stable initial release.

### 15.1 Storage Analyzer

Potential functionality:

- Directory size analysis.
- Storage utilization visualization.
- File type distribution.
- Large file identification.
- Storage optimization recommendations.

### 15.2 File Organizer

Potential functionality:

- File classification.
- Rule-based organization.
- Bulk renaming.
- Controlled file movement.
- Organization history.

### 15.3 Cloud Authentication

Potential functionality:

- Online account registration.
- Online authentication.
- Account recovery.
- Cross-device identity.
- Integration with the existing authentication interface.

Cloud authentication provider selection remains deferred.

### 15.4 Cloud Synchronization

Potential functionality:

- Synchronized user preferences.
- Cross-device application settings.
- Optional synchronized activity records.
- User-controlled data synchronization.

User files and scan records must not be uploaded without explicit authorization.

### 15.5 Software Licensing and Premium Features

Potential functionality:

- Software license management.
- Feature entitlement management.
- Premium modules.
- Subscription management.
- Account-based access control.

Any future commercial licensing model must remain consistent with the project's existing open-source license obligations.

### 15.6 Automated Software Updates

Potential functionality:

- Release version checking.
- Update notifications.
- Installer integrity verification.
- Controlled update installation.
- User data preservation.

### 15.7 Continuous Integration and Deployment

Potential functionality:

- Automated testing through GitHub Actions.
- Automated source code quality checks.
- Automated application builds.
- Automated installer generation.
- Automated release preparation.

Basic continuous integration may be introduced earlier when appropriate.

### 15.8 Additional Platform Support

Potential functionality:

- Linux compatibility.
- macOS compatibility.
- Platform-specific packaging.
- Platform-specific file operations.

### Completion Criteria

Future modules will have their own requirements, development phases, dependencies and acceptance criteria.

Future functionality is not required for the initial FileIntelligence release.

### Dependencies

Phase 10 and applicable module-specific prerequisites.

## 16. Development Milestones

| Milestone | Description | Required Phase |
|---|---|---|
| M0 | Project documentation established | Phase 0 |
| M1 | First executable Python application | Phase 1 |
| M2 | Working duplicate detection engine | Phase 2 |
| M3 | Functional graphical desktop application | Phase 3 |
| M4 | Persistent local database | Phase 4 |
| M5 | Working local account system | Phase 5 |
| M6 | Recoverable authenticated scan sessions | Phase 6 |
| M7 | Controlled duplicate file removal | Phase 7 |
| M8 | Validated integrated application | Phase 8 |
| M9 | Installable Windows application | Phase 9 |
| M10 | Publicly downloadable software release | Phase 10 |

Each milestone represents a demonstrable development outcome.

## 17. Development Dependencies

The primary development sequence is:

Project Initialization  
→ Development Environment  
→ Core Scanning Engine  
→ Application Shell  
→ Database and Persistence  
→ Local Authentication  
→ Session Recovery  
→ Safe File Management  
→ Integration and Validation  
→ Packaging and Installation  
→ Public Release

Individual tasks may overlap when appropriate.

Changes to the development sequence must not bypass essential dependencies, safety requirements or validation criteria.

## 18. Proposed Versioning Strategy

The project will use Semantic Versioning principles.

Version numbers follow the format:

MAJOR.MINOR.PATCH

- MAJOR: Incompatible or significant product changes.
- MINOR: Backward-compatible functionality additions.
- PATCH: Backward-compatible fixes.

The proposed development milestones are:

| Version | Proposed Capability |
|---|---|
| 0.1.0 | Initial application foundation |
| 0.2.0 | Core duplicate detection engine |
| 0.3.0 | Graphical application shell |
| 0.4.0 | Local database integration |
| 0.5.0 | Local authentication |
| 0.6.0 | Persistent scan sessions |
| 0.7.0 | Safe file management |
| 0.8.0 | Integrated application validation |
| 0.9.0 | Windows installer and release candidate preparation |
| 1.0.0 | First stable public release |

These versions are proposed internal development milestones rather than commitments to publish every version publicly.

A version must not be described as stable until applicable release criteria have been satisfied.

## 19. Git and Branch Management

The main branch represents the stable project baseline.

Development should occur in appropriate feature or development branches.

Proposed branch names include:

- feature-project-foundation
- feature-scanning-engine
- feature-duplicate-detection
- feature-application-shell
- feature-database
- feature-local-authentication
- feature-session-recovery
- feature-file-management
- feature-windows-installer
- release/v1.0.0

Branch names are illustrative and may be adjusted according to development requirements.

Changes should be reviewed and tested before merging into the main branch.

Commit messages should follow the development guidelines established in AGENTS.md.

## 20. Continuous Testing Policy

Testing must occur throughout development rather than only during Phase 8.

Each phase should introduce relevant tests for newly implemented functionality.

Phase 8 represents comprehensive integration and release validation.

Previously validated functionality should be included in regression testing when significant changes are introduced.

## 21. Schedule Management

The roadmap is milestone-based rather than deadline-based.

Development duration will depend on:

- Project owner availability.
- Learning requirements.
- Technical complexity.
- Implementation challenges.
- Testing outcomes.
- Required architectural changes.

Development phases should not be marked complete solely to satisfy an estimated schedule.

Time estimates may be introduced when individual requirements are sufficiently understood.

## 22. Roadmap Governance

This roadmap is a living project document.

It must be reviewed when:

- A development phase is completed.
- Requirements change.
- New technical dependencies are identified.
- Significant risks emerge.
- Architectural decisions change.
- Testing identifies substantial issues.
- A new release is planned.

Changes to the roadmap should be reflected in PROJECT_STATUS.md and other relevant documentation.

## 23. Initial Release Definition

The first stable public release should provide:

- A professionally installable Windows desktop application.
- A single-window modular graphical interface.
- Functional duplicate file detection.
- Multiple directory scanning.
- Guest access.
- Offline local account registration and authentication.
- Persistent account-specific scan history.
- Interrupted scan recovery.
- Safe duplicate file selection and removal.
- Protected directory handling.
- Relevant operation history.
- Documented installation and usage instructions.
- Public software distribution through GitHub Releases and Google Sites.

Cloud authentication, cloud synchronization, premium features and additional file management modules are not required for the first stable release.

## 24. Long-Term Vision

FileIntelligence is intended to evolve into a modular intelligent file management platform.

The initial Duplicate Cleaner module establishes the technical foundation for future capabilities.

The long-term objective is to maintain a reliable, extensible and professionally developed application while demonstrating practical software engineering competencies.

---

Current work covers paired prototype validation.

Next steps are tracked in PROJECT_STATUS.md.
