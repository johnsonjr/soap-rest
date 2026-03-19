from datetime import date, datetime, timezone
from threading import Lock
from uuid import UUID, uuid4

from app.exceptions import ResourceNotFoundError
from app.schemas.task import Task, TaskCreate, TaskPriority, TaskStatus, TaskUpdate


class TaskService:
    def __init__(self, *, seed_demo_data: bool = True) -> None:
        self._tasks: dict[UUID, Task] = {}
        self._lock = Lock()

        if seed_demo_data:
            self._seed_demo_tasks()

    def list_tasks(
        self,
        *,
        owner_id: str,
        status: TaskStatus | None = None,
        q: str | None = None,
        limit: int = 20,
        offset: int = 0,
    ) -> tuple[list[Task], int]:
        items = [task for task in self._tasks.values() if task.owner_id == owner_id]

        if status is not None:
            items = [task for task in items if task.status == status]

        if q:
            query = q.casefold()
            items = [
                task
                for task in items
                if query in task.title.casefold()
                or (task.description and query in task.description.casefold())
                or any(query in tag.casefold() for tag in task.tags)
            ]

        items.sort(key=lambda task: task.created_at, reverse=True)
        total = len(items)
        return items[offset : offset + limit], total

    def create_task(self, *, owner_id: str, task_in: TaskCreate) -> Task:
        now = datetime.now(timezone.utc)
        task = Task(
            id=uuid4(),
            owner_id=owner_id,
            created_at=now,
            updated_at=now,
            **task_in.model_dump(),
        )

        with self._lock:
            self._tasks[task.id] = task

        return task

    def get_task(self, *, task_id: UUID, owner_id: str) -> Task:
        task = self._tasks.get(task_id)
        if task is None or task.owner_id != owner_id:
            raise ResourceNotFoundError("Task", str(task_id))
        return task

    def update_task(self, *, task_id: UUID, owner_id: str, task_in: TaskUpdate) -> Task:
        existing = self.get_task(task_id=task_id, owner_id=owner_id)
        changes = task_in.model_dump(exclude_unset=True)
        updated = existing.model_copy(
            update={
                **changes,
                "updated_at": datetime.now(timezone.utc),
            }
        )

        with self._lock:
            self._tasks[task_id] = updated

        return updated

    def delete_task(self, *, task_id: UUID, owner_id: str) -> None:
        self.get_task(task_id=task_id, owner_id=owner_id)

        with self._lock:
            self._tasks.pop(task_id, None)

    def _seed_demo_tasks(self) -> None:
        demo_tasks = [
            TaskCreate(
                title="Validate the MVP scope",
                description="List the smallest useful feature set before building.",
                priority=TaskPriority.high,
                tags=["planning", "mvp"],
                due_date=date.today(),
            ),
            TaskCreate(
                title="Wire the first API endpoints",
                description="Add auth, health, and one CRUD resource.",
                status=TaskStatus.in_progress,
                tags=["backend", "api"],
            ),
        ]

        for task in demo_tasks:
            self.create_task(owner_id="user-demo", task_in=task)
