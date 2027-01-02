"""Generated from Smithy shape ``com.amazonaws.migrationhubrefactorspaces#HttpMethods``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migration_hub_refactor_spaces.types.http_method

HttpMethods: TypeAlias = list[
    "capo_migration_hub_refactor_spaces.types.http_method.HttpMethod"
]


# --- restJson1 ser/de ---
def _serialize_json(value: HttpMethods) -> list:
    return list(value)


def _deserialize_json(data: list) -> HttpMethods:
    return [item for item in data if item is not None]
