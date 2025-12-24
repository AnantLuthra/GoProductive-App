from flask_sqlalchemy import SQLAlchemy
from flask_security import UserMixin, RoleMixin
import enum

db = SQLAlchemy()

# if using flask security .. it has some assumptions for the db class.

# User, Role class should be their, with many to many relationship
# user table should have id, email, password.

class User(db.Model, UserMixin):  #use

    id = db.Column(db.Integer, primary_key = True)
    email = db.Column(db.String(), unique = True, nullable = False)
    password = db.Column(db.String(), nullable = False)
    fullname = db.Column(db.String, nullable=False)
    qualification = db.Column(db.String, nullable=False)
    dob = db.Column(db.Date, nullable=False)

    fs_uniquifier = db.Column(db.String(), unique = True, nullable = False)
    active = db.Column(db.Boolean(), nullable = False)

    roles = db.relationship('Role', backref = "bearers", secondary = "users_roles")
    tasks = db.relationship("Tasks", backref="user", lazy=True, cascade="all,delete")
    notes = db.relationship("Notes", backref="user", lazy=True, cascade="all,delete")


class Role(db.Model, RoleMixin): #use

    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(), nullable = False)
    description = db.Column(db.String())


class UsersRoles(db.Model):  #use

    id = db.Column(db.Integer, primary_key = True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    role_id = db.Column(db.Integer, db.ForeignKey('role.id'))

class PriorityEnum(enum.Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"

class StatusEnum(enum.Enum):
    TODO = "Todo"
    IN_PROGRESS = "In Progress"
    DONE = "Done"


class Tasks(db.Model): #use
    __tablename__ = "tasks"
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    title = db.Column(db.String, nullable=False)
    description = db.Column(db.String)
    due_date = db.Column(db.Date, nullable=False)
    priority = db.Column(db.Enum(PriorityEnum), nullable=False, default=PriorityEnum.MEDIUM) 
    status = db.Column(db.Enum(StatusEnum), nullable=False, default=StatusEnum.TODO)
    created_at = db.Column(db.DateTime, nullable=False)

    # # Create task
    # new_task = Tasks(
    #     user_id=1,
    #     title="Complete project",
    #     priority=PriorityEnum.HIGH,
    #     status=StatusEnum.TODO,
    #     # ...
    # )

    # # Access values
    # print(task.priority.value)  # "High"
    # print(task.status.value) 

class Notes(db.Model): # use
    __tablename__ = "notes"
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    title = db.Column(db.String, nullable=False)
    content = db.Column(db.String)
    created_at = db.Column(db.DateTime, nullable=False)

