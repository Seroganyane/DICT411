# Task Management System

A comprehensive task management system built with Python, MongoDB, and Tkinter that demonstrates advanced NoSQL database operations and GUI development.

## Requirements Met ✅

### 1. NoSQL Database
- **Database**: MongoDB
- **Connection**: Local MongoDB instance (`mongodb://localhost:27017/`)
- **Collection**: `task_manager.users`

### 2. Complex Data Structures
The system uses sophisticated MongoDB document structures:

- **Arrays**: `skills` (string array), `technologies` (nested in projects)
- **Embedded Documents**: `tasks` with `title` and `status` fields
- **Arrays of Embedded Documents**: `tasks` array containing multiple task objects
- **Nested Structures**: `projects` array with embedded documents containing nested arrays

Example document structure:
```json
{
  "name": "John Doe",
  "skills": ["Python", "MongoDB", "Tkinter"],
  "tasks": [
    {"title": "Design database", "status": "Completed"},
    {"title": "Implement GUI", "status": "In Progress"}
  ],
  "projects": [
    {
      "name": "Task Manager",
      "technologies": ["Python", "MongoDB"],
      "status": "Active"
    }
  ]
}
```

### 3. GUI Implementation
- **Framework**: Tkinter with ttk styling
- **Features**:
  - User-friendly form inputs
  - Data table with sorting and scrolling
  - Interactive charts (Bar, Pie, Line) using Matplotlib
  - Dashboard cards showing statistics
  - Comprehensive button panel for operations

### 4. CRUD Operations with Array Modifications
Complete Create, Read, Update, Delete operations including:

- **Create**: Add new users with complex data structures
- **Read**: Retrieve and display all user data
- **Update**: Modify user information and array contents
- **Delete**: Remove users from database

**Array-Specific Operations**:
- `add_skill_to_user()`: Add skills to user's skills array
- `remove_skill_from_user()`: Remove skills from array
- `add_task_to_user()`: Add new tasks to tasks array
- `update_task_status()`: Modify task status in array
- `update_task_title()`: Modify task title in array
- `remove_task_from_user()`: Remove tasks from array

### 5. Custom Reports
- **CSV Export**: Generate timestamped CSV files with all user and task data
- **Dynamic Queries**: Real-time database queries for reports
- **Data Visualization**: Charts showing task status distribution, skills popularity, and user productivity
- **Activity Tracking**: Real-time logging and display of user actions

### 6. Aggregation Pipeline Reports
Advanced MongoDB aggregation pipelines for analytical reporting:

- **Status Report**: Task counts by status (Completed, In Progress, Pending)
- **Tasks Per User**: User productivity ranking
- **Top Skills**: Most common skills across all users
- **Completed Tasks Report**: Detailed breakdown of completed work
- **Productivity Report**: Comprehensive user performance analysis

## Installation & Setup

### Prerequisites
1. **Python 3.7+**
2. **MongoDB**: Install and start MongoDB service
3. **Required Python packages**:
   ```bash
   pip install pymongo tkinter matplotlib
   ```

### Running the Application
1. Start MongoDB service
2. Run the GUI application:
   ```bash
   python GUI.py
   ```

### Testing
Run the comprehensive test suite:
```bash
python test_requirements.py
```

## File Structure
```
├── db.py              # MongoDB connection and collection setup
├── crud.py            # Database operations, aggregation pipelines, and activity logging
├── GUI.py             # Tkinter-based graphical user interface with Recent Activities
├── test_requirements.py # Comprehensive requirements verification
└── report.csv         # Sample exported report
```

## Database Collections
- **`users`**: Main user data with complex document structures
- **`activities`**: Activity log for tracking user actions and system events

## Usage Guide

### GUI Operations

1. **Add User**: Fill name, skills (comma-separated), task, and status, then click "Add User"
2. **Update User**: Select user, modify fields, click "Update User"
3. **Delete User**: Select user, click "Delete User"
4. **Array Operations**:
   - **Add Skill**: Select user, enter skill, click "Add Skill"
   - **Remove Skill**: Select user, enter skill to remove, click "Remove Skill"
   - **Add Task**: Select user, enter task and status, click "Add Task"
   - **Update Status**: Select user, choose status, click "Update Status"
5. **Reports**:
   - **Export CSV**: Generate timestamped CSV report
   - **Aggregation Report**: Create detailed text report with all analytics

### Charts
- **Bar Chart**: Task status distribution
- **Pie Chart**: Skills popularity
- **Line Chart**: Tasks per user comparison

### Recent Activities
The system now includes a **Recent Activities** section that logs and displays the last 8 user actions in real-time:

- **Activity Types Tracked**:
  - `ADD_USER`: When new users are added to the system
  - `UPDATE_USER`: When user information is modified
  - `DELETE_USER`: When users are removed
  - `ADD_SKILL`: When skills are added to users
  - `REMOVE_SKILL`: When skills are removed from users
  - `ADD_TASK`: When tasks are added to users
  - `UPDATE_TASK_STATUS`: When task status is changed
  - `UPDATE_TASK_TITLE`: When task titles are modified

- **Features**:
  - Real-time activity logging with timestamps
  - Automatic refresh after each operation
  - Clean, chronological display (most recent first)
  - Persistent storage in MongoDB `activities` collection
  - Automatic cleanup of activities older than 30 days

## Database Schema

### Collection: `users`
- `name` (string): User name
- `skills` (array): List of user skills
- `tasks` (array): List of task objects
  - `title` (string): Task description
  - `status` (string): Task status (Pending/In Progress/Completed)
- `projects` (array): List of project objects (optional)
  - `name` (string): Project name
  - `technologies` (array): Tech stack
  - `status` (string): Project status

## Aggregation Examples

### Status Report Pipeline
```javascript
[
  {"$unwind": "$tasks"},
  {"$group": {"_id": "$tasks.status", "count": {"$sum": 1}}}
]
```

### Tasks Per User Pipeline
```javascript
[
  {
    "$group": {
      "_id": "$name",
      "total_tasks": {"$sum": {"$size": {"$ifNull": ["$tasks", []]}}}
    }
  },
  {"$sort": {"total_tasks": -1}}
]
```

## Testing Results

All requirements verified through automated testing:
- ✅ NoSQL Database implementation
- ✅ Complex data structures (arrays, embedded documents)
- ✅ GUI with full CRUD operations
- ✅ Array modification capabilities
- ✅ Custom report generation
- ✅ Aggregation pipeline analytics

**Test Results**: 5/5 requirements met successfully.