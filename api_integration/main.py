from source_client import get_users
from target_cleint import create_user
from models import TargetUser, SourceUser
from mapper import map_user
from pydantic import TypeAdapter, ValidationError
raw_users = get_users()

if not raw_users:
    print("No users received.")
    raise SystemExit(1)

adapter = TypeAdapter(list[SourceUser])

try:
    validated_users = adapter.validate_python(raw_users)
except ValidationError as exc:
    print(f"Validation error: {exc}")
    raise SystemExit(1)


for user in validated_users:
    target_user = map_user(user)
    result = create_user(target_user)
    print(result)