from datetime import datetime
from flask_restful import Api, Resource, marshal_with
from flask import jsonify, request, current_app as app
from flask_security import auth_required, current_user
from application.models import db, User, Role, UsersRoles, Tasks, PriorityEnum, StatusEnum, Notes


api = Api(prefix='/api')



#-------------- API for user related data fetch --------------#
class UserDetail(Resource):

    @auth_required('token')
    def get(self):

        try:
            email = current_user.email

            userData = User.query.filter_by(email = email).first()

            # if user not present
            if not userData:
                response = jsonify({
                    "error": "User not found"
                })
                response.status_code = 404
                return response

            response = jsonify({
                "id": userData.id,
                "fullname": userData.fullname,
                "email": userData.email,
                "qualification": userData.qualification,
                "dob": userData.dob.isoformat()
            })
            response.status_code = 200
            return response
        
        except Exception as e:
            response = jsonify({
                "error": f"{str(e)}"
            })
            response.status_code = 500

            return response



class TaskClass(Resource):

    # fetching tasks
    @auth_required('token')
    def get(self):
    
        try:

            taskData = Tasks.query.filter_by(user_id = current_user.id).all()

            if not taskData:
                response = jsonify({
                    "message": "No Tasks Present"
                })
                response.status_code = 200
                return response


            response = jsonify([{
                                "task_id": task.id,
                                "title": task.title,
                                 "description": task.description,
                                 "due_date": task.due_date,
                                 "priority": task.priority.value,
                                 "status": task.status.value,
                                 "created_at": task.created_at} for task in taskData])
            response.code = 200

            return response

        except Exception as e:

            print(e)
            response = jsonify({
                    "message": f"Error: {e}"
                })
            response.status_code = 500
            return response


    # Creating a task
    @auth_required('token')
    def post(self):
        try:
            data = request.get_json()

            title = data.get('title')
            description = data.get('description')
            due_date = data.get('due_date')
            priority = data.get('priority')


            try:
                due_date = datetime.strptime(due_date, '%Y-%m-%d').date()
            except ValueError:
                return jsonify({"message": "Invalid date format"}), 400

            # if argument not provided properly.
            if not title or not description or priority == "" or priority not in ["1", "2", "3"]:
                response = jsonify({
                    "message": "invalid inputs"
                })
                response.status_code = 404
                return response
            
            try:
                priority = PriorityEnum.LOW if priority == "1" else PriorityEnum.MEDIUM if priority == "2" else PriorityEnum.HIGH

                newTask = Tasks(user_id = current_user.id, title = title, description = description, due_date = due_date, priority = priority, created_at = datetime.now())
                
                db.session.add(newTask)
                db.session.commit()

                response = jsonify({
                    "message": "task created successfully!"
                })
                response.status_code = 201
                return response

            except Exception as e:
                # if couldn't create new task.
                db.session.rollback()
                print(e)

                response = jsonify({
                    "message": f"Error: {e}"
                })
                response.status_code = 404
                return response
            

        except Exception as e:

            response = jsonify({
                    "message": f"Error: {e}"
                })
            response.status_code = 500
            return response
    
    # edit task
    @auth_required('token')
    def put(self, task_id):
        try:
            data = request.get_json()
            title = data.get('title')
            description = data.get('description')
            due_date = data.get('due_date')
            priority = data.get('priority')
            status = data.get('status')

            try:
                due_date = datetime.strptime(due_date, '%Y-%m-%d').date()
            except ValueError:
                return jsonify({"message": "Invalid date format"}), 400

            if not title or not description or priority == "" or priority not in ["1", "2", "3"] or not status:
                response = jsonify({"message": "invalid inputs"})
                response.status_code = 400
                return response
        
            task = Tasks.query.filter_by(id=task_id, user_id=current_user.id).first()

            if not task:
                response = jsonify({"message": "No task present with this ID"})
                response.status_code = 404
                return response

            try:
                task.title = title
                task.description = description
                task.due_date = due_date
                task.priority = PriorityEnum.LOW if priority == "1" else PriorityEnum.MEDIUM if priority == "2" else PriorityEnum.HIGH
                task.status = StatusEnum.TODO if status == "Todo" else StatusEnum.IN_PROGRESS if status == "In Progress" else StatusEnum.DONE
                db.session.commit()

                response = jsonify({"message": "Task updated successfully"})
                response.status_code = 200
                return response

            except Exception as e:
                db.session.rollback()

                response = jsonify({
                    "message": f"Error: {e}",
                })
                response.status_code = 500

                return response
            
        
        except Exception as e:
            response = jsonify({"message": f"Error: {e}"})
            response.status_code = 500
            return response
    

    # Deleting a task
    @auth_required('token')
    def delete(self):
        
        try:
            task_id = request.args.get('task_id')

            if not task_id:
                response = jsonify({
                    "message": "Error: Provide task id in parameter"
                })
                response.status_code = 400
                return response
            
            task = Tasks.query.filter_by(id = int(task_id), user_id=current_user.id).first()

            if not task:
                response = jsonify({
                    "message": "Error: No task present with this ID"
                })
                response.status_code = 404
                return response

            try: #trying to delete a task
                db.session.delete(task)
                db.session.commit()

                response = jsonify({
                    "message": "Task deleted successfully"
                })
                response.status_code = 200
                return response

            except Exception as e:
                
                #if couldn't delete task doing rollback.
                db.session.rollback()

                response = jsonify({
                    "message": f"Error: {e}"
                })
                response.status_code = 500
                return response     


        except Exception as e:

            db.session.rollback()

            response = jsonify({
                "message": f"Error: {e}"
            })
            response.status_code = 500
            return response     



class NoteClass(Resource):

    # fetching notes
    @auth_required('token')
    def get(self):
    
        try:

            noteData = Notes.query.filter_by(user_id = current_user.id).all()

            if not noteData:
                response = jsonify({
                    "message": "No Notes Present"
                })
                response.status_code = 200
                return response


            response = jsonify([{
                                "note_id": note.id,
                                "title": note.title,
                                "content": note.content,
                                "created_at": note.created_at} for note in noteData])
            response.code = 200

            return response

        except Exception as e:

            print(e)
            response = jsonify({
                    "message": f"Error: {e}"
                })
            response.status_code = 500
            return response


    # Creating a note
    @auth_required('token')
    def post(self):
        try:
            data = request.get_json()

            title = data.get('title')
            content = data.get('content')

            # if argument not provided properly.
            if not title or not content:
                response = jsonify({
                    "message": "invalid inputs"
                })
                response.status_code = 404
                return response
            
            try:
                newNote = Notes(user_id = current_user.id, title = title, content = content, created_at = datetime.now())
                
                db.session.add(newNote)
                db.session.commit()

                response = jsonify({
                    "message": "note created successfully!"
                })
                response.status_code = 201
                return response

            except Exception as e:
                # if couldn't create new note.
                db.session.rollback()
                print(e)

                response = jsonify({
                    "message": f"Error: {e}"
                })
                response.status_code = 404
                return response
            

        except Exception as e:

            response = jsonify({
                    "message": f"Error: {e}"
                })
            response.status_code = 500
            return response
    
    # edit note
    @auth_required('token')
    def put(self, note_id):
        try:
            data = request.get_json()
            title = data.get('title')
            content = data.get('content')

            if not title or not content:
                response = jsonify({"message": "invalid inputs"})
                response.status_code = 400
                return response
        
            note = Notes.query.filter_by(id=note_id, user_id=current_user.id).first()

            if not note:
                response = jsonify({"message": "No note present with this ID"})
                response.status_code = 404
                return response

            try:
                note.title = title
                note.content = content
                db.session.commit()

                response = jsonify({"message": "Note updated successfully"})
                response.status_code = 200
                return response

            except Exception as e:
                db.session.rollback()

                response = jsonify({
                    "message": f"Error: {e}",
                })
                response.status_code = 500

                return response
            
        
        except Exception as e:
            response = jsonify({"message": f"Error: {e}"})
            response.status_code = 500
            return response
    

    # Deleting a note
    @auth_required('token')
    def delete(self):
        
        try:
            note_id = request.args.get('note_id')

            if not note_id:
                response = jsonify({
                    "message": "Error: Provide note id in parameter"
                })
                response.status_code = 400
                return response
            
            note = Notes.query.filter_by(id = int(note_id), user_id=current_user.id).first()

            if not note:
                response = jsonify({
                    "message": "Error: No note present with this ID"
                })
                response.status_code = 404
                return response

            try: #trying to delete a note
                db.session.delete(note)
                db.session.commit()

                response = jsonify({
                    "message": "Note deleted successfully"
                })
                response.status_code = 200
                return response

            except Exception as e:
                
                #if couldn't delete note doing rollback.
                db.session.rollback()

                response = jsonify({
                    "message": f"Error: {e}"
                })
                response.status_code = 500
                return response     


        except Exception as e:

            db.session.rollback()

            response = jsonify({
                "message": f"Error: {e}"
            })
            response.status_code = 500
            return response     


class UserSummary(Resource):
    """
    Class for Getting aggregate statistics across all users (privacy-friendly)
    """
    @auth_required('token')
    def get(self):
        try:
            all_users = User.query.all()
            # Filter out admin users, only count students
            students = [user for user in all_users if "student" in [role.name for role in user.roles]]
            
            total_users = len(students)
            
            # Count all tasks and notes across all users
            all_tasks = Tasks.query.all()
            all_notes = Notes.query.all()
            
            total_tasks = len(all_tasks)
            total_notes = len(all_notes)
            
            # Calculate average tasks per user
            avg_tasks_per_user = round(total_tasks / total_users, 1) if total_users > 0 else 0
            
            # Count active users (users who created/updated tasks in last 7 days)
            from datetime import timedelta
            seven_days_ago = datetime.now() - timedelta(days=7)
            
            active_user_ids = set()
            for task in all_tasks:
                if task.created_at >= seven_days_ago:
                    active_user_ids.add(task.user_id)
            
            for note in all_notes:
                if note.created_at >= seven_days_ago:
                    active_user_ids.add(note.user_id)
            
            active_users = len(active_user_ids)
            
            # Task status breakdown
            completed_tasks = len([t for t in all_tasks if t.status == StatusEnum.DONE])
            in_progress_tasks = len([t for t in all_tasks if t.status == StatusEnum.IN_PROGRESS])
            todo_tasks = len([t for t in all_tasks if t.status == StatusEnum.TODO])
            
            # Priority breakdown
            high_priority = len([t for t in all_tasks if t.priority == PriorityEnum.HIGH])
            medium_priority = len([t for t in all_tasks if t.priority == PriorityEnum.MEDIUM])
            low_priority = len([t for t in all_tasks if t.priority == PriorityEnum.LOW])
            
            summary_data = {
                "total_users": total_users,
                "total_tasks": total_tasks,
                "total_notes": total_notes,
                "avg_tasks_per_user": avg_tasks_per_user,
                "active_users_last_7_days": active_users,
                "task_status": {
                    "completed": completed_tasks,
                    "in_progress": in_progress_tasks,
                    "todo": todo_tasks
                },
                "task_priority": {
                    "high": high_priority,
                    "medium": medium_priority,
                    "low": low_priority
                }
            }
            
            response = jsonify(summary_data)
            response.status_code = 200
            return response

        except Exception as e:
            response = jsonify({
                "message": f"Error: {e}"
            })
            response.status_code = 500
            return response
        

api.add_resource(UserDetail, '/student')
api.add_resource(TaskClass, '/task/details', '/task/add', '/task/delete', '/task/update/<int:task_id>')
api.add_resource(NoteClass, '/note/details', '/note/add', '/note/delete', '/note/update/<int:note_id>')
api.add_resource(UserSummary, '/admin/UserSummary')