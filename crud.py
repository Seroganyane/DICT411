from db import collection

def add_task(data):
    collection.insert_one(data)
    log_activity("ADD_USER", data.get("name", "Unknown"),
                  f"Added new user with skills: {', '.join(data.get('skills', []))}")

def get_tasks():
    return list(collection.find())

def delete_task(name):
    collection.delete_one({"name": name})
    log_activity("DELETE_USER", name, "User and all data deleted")

def update_task(name, update_data):
    collection.update_one({"name": name}, {"$set": update_data})
    details = []
    if "skills" in update_data:
        details.append(f"skills updated: {', '.join(update_data['skills'])}")
    if "tasks" in update_data:
        task_count = len(update_data["tasks"])
        details.append(f"{task_count} task(s) updated")
    log_activity("UPDATE_USER", name, "; ".join(details))

# Enhanced CRUD for array operations
def add_skill_to_user(name, skill):
    """Add a skill to a user's skills array"""
    collection.update_one(
        {"name": name},
        {"$addToSet": {"skills": skill}}  # $addToSet prevents duplicates
    )
    log_activity("ADD_SKILL", name, f"Added skill: {skill}")

def remove_skill_from_user(name, skill):
    """Remove a skill from a user's skills array"""
    collection.update_one(
        {"name": name},
        {"$pull": {"skills": skill}}
    )
    log_activity("REMOVE_SKILL", name, f"Removed skill: {skill}")

def add_task_to_user(name, task_title, status="Pending"):
    """Add a new task to a user's tasks array"""
    collection.update_one(
        {"name": name},
        {"$push": {"tasks": {"title": task_title, "status": status}}}
    )
    log_activity("ADD_TASK", name, f"Added task: '{task_title}' ({status})")

def update_task_status(name, task_index, new_status):
    """Update the status of a specific task in the tasks array"""
    collection.update_one(
        {"name": name},
        {"$set": {f"tasks.{task_index}.status": new_status}}
    )
    log_activity("UPDATE_TASK_STATUS", name, f"Task status updated to: {new_status}")

def update_task_title(name, task_index, new_title):
    """Update the title of a specific task in the tasks array"""
    collection.update_one(
        {"name": name},
        {"$set": {f"tasks.{task_index}.title": new_title}}
    )
    log_activity("UPDATE_TASK_TITLE", name, f"Task title updated to: '{new_title}'")

def remove_task_from_user(name, task_index):
    """Remove a specific task from a user's tasks array"""
    # First get the task to remove it by value
    user = collection.find_one({"name": name})
    if user and "tasks" in user and len(user["tasks"]) > task_index:
        task_to_remove = user["tasks"][task_index]
        collection.update_one(
            {"name": name},
            {"$pull": {"tasks": task_to_remove}}
        )

def get_status_report():
    pipeline = [
        {"$unwind": "$tasks"},
        {"$group": {"_id": "$tasks.status", "count": {"$sum": 1}}}
    ]
    return list(collection.aggregate(pipeline))

def get_tasks_per_user():
    pipeline = [
        {
            "$group": {
                "_id": "$name",
                "total_tasks": {
                    "$sum": {
                        "$size": {
                            "$ifNull": ["$tasks", []]
                        }
                    }
                }
            }
        },
        {"$sort": {"total_tasks": -1}}
    ]
    return list(collection.aggregate(pipeline))

def get_top_skills():
    pipeline = [
        {"$unwind": "$skills"},
        {
            "$group": {
                "_id": "$skills",
                "count": {"$sum": 1}
            }
        },
        {"$sort": {"count": -1}}
    ]
    return list(collection.aggregate(pipeline))

# Additional custom reports
def get_users_with_skill(skill):
    """Find all users who have a specific skill"""
    pipeline = [
        {"$match": {"skills": skill}},
        {"$project": {"name": 1, "skills": 1, "_id": 0}}
    ]
    return list(collection.aggregate(pipeline))

def get_completed_tasks_report():
    """Report on completed tasks by user"""
    pipeline = [
        {"$unwind": "$tasks"},
        {"$match": {"tasks.status": "Completed"}},
        {"$group": {
            "_id": "$name",
            "completed_tasks": {"$push": "$tasks.title"}
        }},
        {"$project": {
            "user": "$_id",
            "completed_tasks": 1,
            "count": {"$size": "$completed_tasks"},
            "_id": 0
        }},
        {"$sort": {"count": -1}}
    ]
    return list(collection.aggregate(pipeline))

def get_productivity_report():
    """Comprehensive productivity report"""
    pipeline = [
        {"$unwind": "$tasks"},
        {"$group": {
            "_id": {"user": "$name", "status": "$tasks.status"},
            "count": {"$sum": 1}
        }},
        {"$group": {
            "_id": "$_id.user",
            "task_breakdown": {
                "$push": {
                    "status": "$_id.status",
                    "count": "$count"
                }
            },
            "total_tasks": {"$sum": "$count"}
        }},
        {"$project": {
            "user": "$_id",
            "total_tasks": 1,
            "task_breakdown": 1,
            "_id": 0
        }},
        {"$sort": {"total_tasks": -1}}
    ]
    return list(collection.aggregate(pipeline))

# -------------------
# Activity Logging
# -------------------
from datetime import datetime

def log_activity(activity_type, user_name, details=""):
    """Log an activity with timestamp"""
    activity = {
        "type": activity_type,
        "user": user_name,
        "details": details,
        "timestamp": datetime.now()
    }
    # Store in a separate collection for activities
    from db import db
    activities_collection = db["activities"]
    activities_collection.insert_one(activity)

def get_recent_activities(limit=10):
    """Get recent activities, most recent first"""
    from db import db
    activities_collection = db["activities"]
    activities = list(activities_collection.find().sort("timestamp", -1).limit(limit))
    return activities

def clear_old_activities(days=30):
    """Clear activities older than specified days"""
    from db import db
    from datetime import timedelta
    cutoff_date = datetime.now() - timedelta(days=days)
    activities_collection = db["activities"]
    activities_collection.delete_many({"timestamp": {"$lt": cutoff_date}})