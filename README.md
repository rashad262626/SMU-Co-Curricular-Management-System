# SMU Co-Curricular Management System (CCMS)

![Odoo](https://img.shields.io/badge/Odoo-19.0-714B67)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?logo=postgresql&logoColor=white)
![Version](https://img.shields.io/badge/Version-19.0.1.6.1-green)
![License](https://img.shields.io/badge/License-LGPL--3-blue)

## Overview

The **SMU Co-Curricular Management System (CCMS)** is a comprehensive educational management solution developed using Odoo 19.

The system enables universities to manage co-curricular activities, student competencies, practical assignments, academic supervision, workshops, assessments, and student progress through a centralized, role-based platform.

It provides dedicated portals for administrators, supervisors, and students, with customizable permissions and centralized administration through the Odoo backend.

## Key Features

### Administration Portal

- Centralized administration dashboard.
- Academic program management.
- Student and supervisor account management.
- Excel-based student import.
- Task creation and assignment.
- Bulk task assignment to multiple students.
- Reusable task briefs.
- Workshop and activity management.
- Student performance and competency tracking.
- Evidence and assessment management.

### Supervisor Portal

- View assigned students.
- Monitor student tasks and progress.
- Review submitted evidence.
- Assess student performance.
- Provide grades and feedback.
- Manage reassessments.
- Track student competencies.

### Student Portal

- Personalized student dashboard.
- View assigned tasks and deadlines.
- Upload supporting evidence.
- View grades and supervisor feedback.
- Track skills and competency development.
- Register for available workshops.
- Monitor task completion and academic progress.

### Advanced Permission Management

The system implements customizable role-based access control with individual account overrides.

Default permission groups:

- Administrator
- Supervisor
- Student

System administrators can:

- Create custom permission groups.
- Assign users to permission groups.
- Configure individual account permissions.
- Restrict viewing, creating, and editing operations.
- Control sidebar menu visibility.
- Restrict assessments and evidence operations.
- Manage permissions directly from the Odoo backend.

Permission levels:

| Level | Description |
|---|---|
| Inherit | Follow the assigned group or default role permissions. |
| Allow | Explicitly grant access to an operation. |
| Deny | Explicitly restrict access to an operation. |

Portal permissions are enforced through server-side access checks, in addition to interface-level visibility controls.

### Task and Assessment Management

- Individual and bulk task assignment.
- Academic program and specialization filtering.
- Task deadlines and assignment dates.
- Custom assessment criteria.
- Automated grade and competency calculations.
- Evidence upload and management.
- Supervisor feedback.
- Safety and assessment requirements.
- Reassessment tracking.
- Reusable task definitions.

### Workshop Management

- Create and edit workshops.
- Manage workshop schedules and venues.
- Configure participant capacity.
- Restrict workshops by academic program.
- Manage student enrollment.
- Monitor available places.
- Track workshop evidence requirements.

### Branding and Customization

- Custom university logo.
- Configurable portal colors.
- Custom login page appearance.
- Custom sidebar colors.
- Configurable buttons and backgrounds.
- Restore default appearance.
- Show or hide the application from the Odoo app launcher.

## Technology Stack

| Technology | Purpose |
|---|---|
| Odoo 19 | Application framework and administration |
| Python | Backend development and business logic |
| PostgreSQL | Database management |
| Odoo ORM | Database models and relationships |
| XML | Backend views and configuration |
| JavaScript | Interactive frontend components |
| HTML5 | Portal interfaces |
| CSS3 | Interface design and styling |
| HTTP Controllers | Portal routing and request processing |

## System Architecture

The application follows Odoo's modular architecture, separating business logic, database models, controllers, views, security configurations, and frontend assets.

```text
co_smu/
├── controllers/
│   ├── portal.py
│   ├── permissions.py
│   ├── task_admin.py
│   └── workshop_admin.py
├── models/
│   ├── core.py
│   ├── permissions.py
│   ├── settings.py
│   ├── branding.py
│   ├── task_admin.py
│   └── workshop_admin.py
├── security/
│   ├── groups.xml
│   └── ir.model.access.csv
├── views/
│   ├── backend.xml
│   ├── portal.xml
│   ├── settings.xml
│   └── branding.xml
├── static/
│   └── src/
│       ├── css/
│       ├── js/
│       └── img/
├── wizard/
├── data/
├── __init__.py
├── __manifest__.py
└── README.md
```

## Portal Routes

| Route | Description |
|---|---|
| `/co/login` | Portal authentication |
| `/co` | Student and supervisor dashboard |
| `/co/tasks` | Tasks and assessments |
| `/co/skills` | Student skill progress |
| `/co/workshops` | Workshops and activities |
| `/admin_co` | Administration dashboard |
| `/admin_co/programs` | Academic programs |
| `/admin_co/students` | Student management |
| `/admin_co/supervisors` | Supervisor management |
| `/admin_co/tasks` | Task management |
| `/admin_co/task-briefs` | Reusable task definitions |
| `/admin_co/workshops` | Workshop administration |

## Installation

### Requirements

- Odoo 19
- Compatible Python environment
- PostgreSQL
- Configured Odoo custom addons directory

### Setup

1. Download or clone the repository.
2. Place the `co_smu` module inside your Odoo custom addons directory.
3. Restart the Odoo server.
4. Enable developer mode.
5. Navigate to **Apps → Update Apps List**.
6. Search for **SMU Co-Curricular Programs**.
7. Install the module.

### Upgrade an Existing Installation

```bash
./odoo-bin -c odoo.conf -d YOUR_DATABASE -u co_smu --stop-after-init
```

Restart Odoo after completing the upgrade.

## Configuration

### Permission Management

Navigate to:

```text
Odoo → SMU CO Administration → Portal Permission Groups
```

For individual account permissions:

```text
Odoo → SMU CO Administration → Portal Users
```

### Application Visibility

```text
Odoo → Settings → SMU CO
```

Enable or disable **Show SMU CO in Odoo apps**.

Hiding the application does not uninstall the module or disable the separate co-curricular portals.

### Branding

```text
Odoo → SMU CO Administration → Portal Logo & Colors
```

## Multi-Program Support

The system supports multiple academic programs and is designed to accommodate different university departments, including:

- Engineering
- Information Technology
- Communication Engineering
- Business Administration
- Health Sciences

Additional academic programs can be configured without modifying the core application.

## Security

- Role-based access control.
- Individual permission overrides.
- Server-side portal permission validation.
- Restricted administrative operations.
- Odoo backend access controls.
- Configurable menu visibility.
- Role-based student and supervisor access.

## Project Objectives

- Digitize university co-curricular activities.
- Reduce manual administrative work.
- Improve student performance monitoring.
- Centralize academic supervision.
- Standardize competency-based assessments.
- Improve evidence and feedback management.
- Provide a scalable platform for multiple academic programs.

## Current Version

**19.0.1.6.1**

Compatible with Odoo 19.

## Developer

**Rashad Alabdali**

Software Developer | Odoo Developer | IT Engineer

- GitHub: [@rashad262626](https://github.com/rashad262626)

## License

LGPL-3, as declared in the module manifest.

---

**SMU CCMS — Empowering education through digital transformation.**<img width="1517" height="983" alt="Screenshot From 2026-12-02 04-13-58" src="https://github.com/user-attachments/assets/8327c406-3091-43df-8b87-58944b6a7fc6" />
<img width="1517" height="983" alt="Screenshot From 2026-12-02 04-13-48" src="https://github.com/user-attachments/assets/61533c10-0c00-45b2-9339-47df82fd4297" />
<img width="1517" height="983" alt="Screenshot From 2026-12-02 04-13-22" src="https://github.com/user-attachments/assets/038ae377-b2df-4082-915d-34040e9bbd46" />
