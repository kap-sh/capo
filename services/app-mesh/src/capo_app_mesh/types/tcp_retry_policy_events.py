"""Generated from Smithy shape ``com.amazonaws.appmesh#TcpRetryPolicyEvents``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_app_mesh.types.tcp_retry_policy_event

TcpRetryPolicyEvents: TypeAlias = list[
    "capo_app_mesh.types.tcp_retry_policy_event.TcpRetryPolicyEvent"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TcpRetryPolicyEvents) -> list:
    return list(value)


def _deserialize_json(data: list) -> TcpRetryPolicyEvents:
    return [item for item in data if item is not None]
