"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#DeleteScheduledActionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.scheduled_action_response


class DeleteScheduledActionResponse(TypedDict, closed=True):
    scheduled_action: NotRequired[
        "capo_redshift_serverless.types.scheduled_action_response.ScheduledActionResponse"
    ]
    """<p>The deleted scheduled action object.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteScheduledActionResponse:
    out: DeleteScheduledActionResponse = {}  # type: ignore[typeddict-item]
    if data.get("scheduledAction") is not None:
        import capo_redshift_serverless.types.scheduled_action_response

        out["scheduled_action"] = (
            capo_redshift_serverless.types.scheduled_action_response._deserialize_aws_json_1_1(
                data["scheduledAction"]
            )
        )
    return out
