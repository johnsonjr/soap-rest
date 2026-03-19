# Auth and Dependencies

## Demo Auth Model

Protected routes use `get_current_user` from `app/api/deps.py`.

The current rule is simple:

- read the `Authorization` header
- compare it to `Bearer demo-token` from settings
- return a demo `CurrentUser` if it matches
- raise `401` if it does not

This is intentionally basic so the MVP sample stays easy to follow.

## Shared Dependencies

`app/api/deps.py` currently exposes:

- `get_settings_dep`
- `get_task_service`
- `get_current_user`

These helpers keep route modules focused on request handling instead of setup plumbing.

## Example Pattern

```python
@router.get("")
def list_tasks(
    current_user: CurrentUser = Depends(get_current_user),
    service: TaskService = Depends(get_task_service),
):
    ...
```

## If You Add Real Auth Later

- keep dependency injection in place
- swap the header check for JWT or session validation
- update tests alongside the dependency changes
- try to preserve route contracts while changing internals
