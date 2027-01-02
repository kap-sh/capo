"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#BatchDeleteAgentErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_discovery_service.types.batch_delete_agent_error

BatchDeleteAgentErrors: TypeAlias = list[
    "capo_application_discovery_service.types.batch_delete_agent_error.BatchDeleteAgentError"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BatchDeleteAgentErrors:
    import capo_application_discovery_service.types.batch_delete_agent_error

    out: BatchDeleteAgentErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_discovery_service.types.batch_delete_agent_error._deserialize_aws_json_1_1(
                item
            )
        )
    return out
