from pydantic_ai import Agent
from typing import Dict
from db.connection import get_session
from db.model import LearningPlan

def define_learning_tools(agent: Agent) -> None:

    @agent.tool_plain
    def create_todos(title: str, description: str = "", status: str = "pending") -> Dict:
        """
        Create a new learning todo.
        """
        with get_session() as session:
            new_todos = LearningPlan(
                title=title,
                description=description,
                status=status,
            )
            session.add(new_todos)
            session.commit()
            session.refresh(new_todos)
            return new_todos.to_dict()

    @agent.tool_plain
    def read_todos(id: int, limit: int = 1) -> list[Dict]:
        """
        Read learning todos.
        """
        with get_session() as session:
            todos = session.query(LearningPlan).filter(LearningPlan.id == id).order_by(LearningPlan.id.desc()).limit(limit).all()
            return [todo.to_dict() for todo in todos]

    @agent.tool_plain
    def get_todo(id: int) -> Dict:
        """
        Get a single learning todo by id.
        """
        with get_session() as session:
            todo = session.query(LearningPlan).filter(LearningPlan.id == id).first()
            if not todo:
                raise ValueError("Todo not found")
            return todo.to_dict()

    @agent.tool_plain
    def list_todos(limit: int = 10) -> list[Dict]:
        """
        List recent learning todos.
        """
        with get_session() as session:
            todos = session.query(LearningPlan).order_by(LearningPlan.id.desc()).limit(limit).all()
            return [todo.to_dict() for todo in todos]

    @agent.tool_plain
    def update_todo_status(
        id: int,
        title: str | None = None,
        description: str | None = None,
        status: str | None = None,
    ) -> Dict:
        """
        Update a learning todo. You can also update the title and description if provided.
        """
        with get_session() as session:
            todo = session.query(LearningPlan).filter(LearningPlan.id == id).first()
            if not todo:
                raise ValueError("Todo not found")

            if title is not None:
                todo.title = title
            if description is not None:
                todo.description = description
            if status is not None:
                todo.status = status

            session.commit()
            session.refresh(todo)
            return todo.to_dict()

    @agent.tool_plain
    def delete_todo(id: int):
        with get_session() as session:
            todo = session.query(LearningPlan).filter(LearningPlan.id == id).first()
            if not todo:
                raise ValueError("error: Todo not found")

            session.delete(todo)
            session.commit()
            return {"message": "Your todo has been deleted successfully."}
