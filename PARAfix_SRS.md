# PARAfix — Software Requirements Specification (SRS)

**Project Name:** PARAfix  
**Version:** 1.0  
**Project Type:** Community-Driven Neighborhood Problem Reporting Platform  
**Backend Stack:** Python, FastAPI, PostgreSQL  
**Project Status:** Planning and Requirements Analysis

---

# 1. Project Overview

PARAfix is a community-driven platform designed to help residents report, track, and resolve neighborhood-level problems.

The platform focuses on everyday issues such as:

- Broken roads and potholes.
- Faulty streetlights.
- Garbage accumulation.
- Blocked drains and waterlogging.
- Illegal dumping.
- Other local infrastructure problems.

In Bangladesh, many neighborhood problems remain unresolved for weeks or months because residents lack a reliable and transparent way to report them and follow up on their progress.

PARAfix aims to solve this problem by providing a centralized platform where residents can submit complaints, moderators can verify and manage them, and administrators can monitor the overall complaint resolution process.

The primary objective is to turn scattered community complaints into an organized and trackable workflow.

# 2. Project Objectives

The main objectives of PARAfix are:

1. Provide residents with a simple platform to report neighborhood problems.
2. Allow residents to track the progress of their submitted complaints.
3. Enable moderators to review and verify complaints within their assigned areas.
4. Allow administrators to manage users, moderators, and complaints.
5. Maintain transparency through complaint status updates.
6. Build a structured database of neighborhood problems for future analysis.

# 3. User Roles and Responsibilities

PARAfix will have three primary user roles.

## 3.1 Resident

A resident is a regular user who wants to report and track neighborhood problems.

A resident should be able to:

- Register an account and log in.
- Manage their basic profile information.
- Submit a complaint with a title, description, category, and location.
- Upload pictures as evidence.
- View their submitted complaints.
- Track the current status of their complaints.
- View complaint details and previous status updates.
- Browse complaints reported by other residents.
- View basic information about complaints in their neighborhood.

## 3.2 Moderator

A moderator is a trusted community member responsible for reviewing and managing complaints within an assigned area.

A moderator should be able to:

- Log in using an authorized moderator account.
- View complaints submitted within their assigned area.
- Review complaint descriptions and uploaded evidence.
- Verify or reject complaints.
- Provide a reason when rejecting a complaint.
- Assign priority levels to verified complaints.
- Update complaint statuses.
- Add notes regarding complaint progress.
- View complaints under their jurisdiction.

## 3.3 Admin

An administrator is responsible for managing the overall platform.

An admin should be able to:

- View all registered users.
- Manage user accounts.
- Assign or revoke moderator roles.
- Assign moderators to specific areas.
- View all complaints across different areas.
- Monitor complaint statuses.
- Manage complaint categories.
- View basic complaint statistics.
- Maintain platform security and data integrity.

# 4. Functional Requirements — Version 1.0 (MVP)

The following features define the minimum viable product of PARAfix.

## 4.1 Authentication and User Management

- Users should be able to register an account.
- Users should be able to log in securely.
- Passwords must be stored using secure password hashing.
- Users should have role-based permissions.
- Residents should not be able to access moderator or admin operations.
- Only administrators can assign moderator roles.
- Users should be able to view and update their basic profile information.

## 4.2 Complaint Management

Residents should be able to create complaints containing:

- Complaint title.
- Complaint description.
- Complaint category.
- Neighborhood or area.
- Specific location details.
- Optional photo evidence.

The system should allow residents to:

- Submit a new complaint.
- View their submitted complaints.
- View individual complaint details.
- Track complaint status.

Moderators should be able to:

- View complaints within their assigned area.
- Review complaint information.
- Verify or reject complaints.
- Assign priority levels.
- Update complaint statuses.

## 4.3 Complaint Categories

The platform should initially support the following categories:

1. Road and Infrastructure.
2. Drainage and Waterlogging.
3. Garbage and Waste Management.
4. Street Lighting.
5. Water Supply.
6. Other.

Administrators should be able to manage complaint categories.

## 4.4 Complaint Priority

Verified complaints should have one of the following priority levels:

- Low
- Medium
- High
- Urgent

Moderators can assign or update the priority based on the seriousness of the problem.

## 4.5 Complaint Status Tracking

Residents should be able to view the current status of their complaints.

The system should maintain a history of status changes, including the person responsible for each update and the time of the update.

## 4.6 Area-Based Complaint Management

The platform should organize users and complaints according to neighborhood areas.

For example:

- Mirpur 1
- Mirpur 2
- Dhanmondi
- Uttara
- Mohammadpur

Each moderator should be assigned to one or more specific areas.

Moderators should only be able to manage complaints belonging to their assigned areas.

Administrators should have access to complaints across all areas.

# 5. Complaint Lifecycle and Workflow

The following workflow describes how a complaint moves through the platform.

## 5.1 Complaint Submission

A resident submits a complaint by providing the required information.

The complaint is initially assigned the status:

**Submitted**

The complaint becomes available for review by the appropriate moderator.

## 5.2 Complaint Review

The moderator reviews:

- Complaint description.
- Category.
- Location.
- Uploaded evidence.

The moderator determines whether the complaint is valid.

The status changes to:

**Under Review**

## 5.3 Complaint Verification

After reviewing the complaint, the moderator can take one of the following actions.

**If the complaint is valid:**

- The complaint is marked as Verified.
- The moderator assigns a priority level.

**If the complaint is invalid:**

- The complaint is marked as Rejected.
- The moderator must provide a rejection reason.
- The resident can view the reason.

**If the complaint is a duplicate:**

- The moderator links it to the original complaint.
- The duplicate complaint is marked as Merged.
- The original complaint remains the primary complaint.

## 5.4 Complaint Progress

After verification, the complaint can move to:

**In Progress**

This indicates that the problem is being addressed.

Moderators can add progress notes and update the complaint timeline.

## 5.5 Complaint Resolution

When the problem is fixed, the moderator can update its status to:

**Resolved**

The resident can review the resolution.

## 5.6 Complaint Closure

After resolution, the complaint can be marked:

**Closed**

The complaint remains available for historical records.

If the problem has not actually been fixed, the complaint can be reopened by an authorized moderator.

A reopened complaint returns to:

**In Progress**

## 5.7 Complaint Archiving

Closed complaints may be archived for record-keeping and future analytics.

Archiving is treated as a separate record-management operation, not as a complaint status.

# 6. Complaint Status Definitions

| Status | Description |
|---|---|
| Submitted | Complaint has been submitted by a resident. |
| Under Review | Moderator is reviewing the complaint. |
| Verified | Complaint has been confirmed as valid. |
| In Progress | Problem is being addressed. |
| Resolved | Problem has been marked as fixed. |
| Closed | Complaint resolution process is complete. |
| Rejected | Complaint has been rejected with a reason. |
| Merged | Complaint has been identified as a duplicate of another complaint. |

**Note:** Merged is a terminal status for a duplicate complaint. It should also store a reference to the original complaint.

# 7. Database Planning — Initial Entities

The following entities are expected to be required in the database.

Their exact columns, data types, primary keys, foreign keys, and relationships will be finalized during the database design phase.

## 7.1 User

Stores information about registered platform users.

Expected information:

- User ID
- Name
- Email
- Password hash
- Phone number
- Role
- Account status
- Created date

## 7.2 Area

Stores neighborhood and geographical area information.

Expected information:

- Area ID
- Area name
- Area description

## 7.3 User Area Assignment

Connects moderators with the areas they are responsible for.

Expected information:

- Assignment ID
- Moderator ID
- Area ID

## 7.4 Complaint

Stores neighborhood complaints submitted by residents.

Expected information:

- Complaint ID
- Resident ID
- Complaint title
- Description
- Category ID
- Area ID
- Specific location
- Priority
- Status
- Submission date
- Last updated date
- Original complaint reference (for duplicate complaints)

## 7.5 Complaint Category

Stores the available complaint categories.

Expected information:

- Category ID
- Category name
- Category description

## 7.6 Complaint Media

Stores references to uploaded complaint photographs.

Expected information:

- Media ID
- Complaint ID
- File location or URL
- Upload date

## 7.7 Complaint History

Stores the history of complaint status changes.

Expected information:

- History ID
- Complaint ID
- Previous status
- New status
- Updated by
- Update note
- Update timestamp

These entities are an initial planning list, not the finalized database schema.

# 8. Non-Functional Requirements

Non-functional requirements describe how the application should behave.

## 8.1 Security

- Passwords must never be stored in plain text.
- Authentication must be implemented securely.
- Role-based access control must be enforced.
- Users must not be allowed to modify complaints belonging to other residents without proper authorization.
- Sensitive configuration values must be stored in environment variables.

## 8.2 Performance

- The API should respond efficiently to normal requests.
- Database queries should avoid unnecessary operations.
- Complaint lists should support pagination as the number of records grows.

## 8.3 Reliability

- Invalid requests should return meaningful error messages.
- Database operations should preserve data integrity.
- Failed operations should not leave partially updated records.

## 8.4 Maintainability

- The backend should have a modular folder structure.
- Business logic should be separated where appropriate.
- Database migrations should be managed using Alembic.
- The API should be documented through FastAPI's automatic documentation.

## 8.5 Scalability

The application should be designed so that additional features can be introduced without completely restructuring the existing backend.

# 9. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| FastAPI | Backend framework |
| PostgreSQL | Relational database |
| SQLAlchemy | Database interaction |
| Pydantic | Request and response validation |
| Alembic | Database migrations |
| JWT | Authentication tokens |
| Passlib / bcrypt | Password hashing |
| Git & GitHub | Version control |
| Postman | API testing |

The exact package versions and authentication implementation will be decided during development.

# 10. Features Planned for Future Versions

The following features are intentionally excluded from Version 1.0.

They may be introduced after the core backend is working.

## 10.1 Community Interaction

- Upvote or confirm existing complaints.
- Comment on complaints.
- Follow complaints.
- Report inappropriate content.
- Merge duplicate complaints through a more advanced workflow.

## 10.2 Notifications

- In-app notifications.
- Email notifications.
- Push notifications.
- Automatic alerts when complaint statuses change.

## 10.3 Location and Maps

- GPS-based location detection.
- Interactive neighborhood maps.
- Nearby complaint discovery.
- Map-based complaint submission.

## 10.4 Additional Complaint Features

- Video evidence uploads.
- Multiple photo uploads.
- Resolution ratings and feedback.
- Advanced complaint search and filtering.

## 10.5 Analytics and Administration

- Complaint trend analysis.
- Area-based statistics.
- Moderator performance reports.
- Advanced admin dashboard.
- Automated reports.

# 11. Project Scope and Limitations

PARAfix Version 1.0 will focus on building a functional backend system.

The initial version will:

- Allow residents to report neighborhood problems.
- Allow moderators to verify and manage complaints.
- Allow administrators to manage users and moderators.
- Track complaint progress.
- Maintain complaint history.
- Organize complaints according to neighborhood areas.

The initial version will not:

- Directly connect to government databases.
- Automatically dispatch municipal workers.
- Guarantee that reported problems will be physically resolved.
- Include a complete mobile application.
- Include advanced real-time notification systems.

The platform will initially provide a structured reporting and monitoring system. Actual physical resolution will depend on the responsible individuals or authorities.

# 12. Development Roadmap

The project will be developed incrementally.

| Phase | Development Task |
|---|---|
| Phase 1 | Requirements Analysis |
| Phase 2 | Database Design and ER Diagram |
| Phase 3 | Project Setup and Database Connection |
| Phase 4 | User Authentication and Authorization |
| Phase 5 | User and Area Management |
| Phase 6 | Complaint Creation and Retrieval |
| Phase 7 | Complaint Verification and Moderation |
| Phase 8 | Complaint Status and History |
| Phase 9 | Testing and Error Handling |
| Phase 10 | API Documentation and Deployment |

# 13. Expected Outcome

At the end of Version 1.0, PARAfix should provide a functional backend application where:

1. Residents can register and submit neighborhood complaints.
2. Complaints are stored in a structured PostgreSQL database.
3. Moderators can manage complaints within their assigned areas.
4. Administrators can manage platform users and moderators.
5. Complaint statuses can be updated and tracked.
6. The system maintains a record of complaint progress.

The completed project will demonstrate practical knowledge of Python, FastAPI, PostgreSQL, database relationships, authentication, authorization, API development, and backend software architecture.

---

**End of Document**

**Project:** PARAfix  
**Document:** Software Requirements Specification  
**Version:** 1.0