"""Generated from Smithy shape ``com.amazonaws.appmesh#HttpRetryPolicyEvents``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_app_mesh.types.http_retry_policy_event

HttpRetryPolicyEvents: TypeAlias = list[
    "capo_app_mesh.types.http_retry_policy_event.HttpRetryPolicyEvent"
]


# --- restJson1 ser/de ---
def _serialize_json(value: HttpRetryPolicyEvents) -> list:
    return list(value)


def _deserialize_json(data: list) -> HttpRetryPolicyEvents:
    return [item for item in data if item is not None]
