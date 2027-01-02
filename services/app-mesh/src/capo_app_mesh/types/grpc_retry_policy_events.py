"""Generated from Smithy shape ``com.amazonaws.appmesh#GrpcRetryPolicyEvents``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_app_mesh.types.grpc_retry_policy_event

GrpcRetryPolicyEvents: TypeAlias = list[
    "capo_app_mesh.types.grpc_retry_policy_event.GrpcRetryPolicyEvent"
]


# --- restJson1 ser/de ---
def _serialize_json(value: GrpcRetryPolicyEvents) -> list:
    return list(value)


def _deserialize_json(data: list) -> GrpcRetryPolicyEvents:
    return [item for item in data if item is not None]
