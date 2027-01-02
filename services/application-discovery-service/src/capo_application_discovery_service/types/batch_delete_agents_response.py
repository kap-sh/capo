"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#BatchDeleteAgentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_discovery_service.types.batch_delete_agent_errors


class BatchDeleteAgentsResponse(TypedDict, closed=True):
    errors: NotRequired[
        "capo_application_discovery_service.types.batch_delete_agent_errors.BatchDeleteAgentErrors"
    ]
    """<p> A list of agent IDs that failed to delete during the deletion task, each paired with an error message. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchDeleteAgentsResponse:
    out: BatchDeleteAgentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("errors") is not None:
        import capo_application_discovery_service.types.batch_delete_agent_errors

        out["errors"] = (
            capo_application_discovery_service.types.batch_delete_agent_errors._deserialize_aws_json_1_1(
                data["errors"]
            )
        )
    return out
