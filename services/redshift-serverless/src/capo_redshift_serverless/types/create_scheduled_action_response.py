"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#CreateScheduledActionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.scheduled_action_response


class CreateScheduledActionResponse(TypedDict, closed=True):
    scheduled_action: NotRequired[
        "capo_redshift_serverless.types.scheduled_action_response.ScheduledActionResponse"
    ]
    """<p>The returned <code>ScheduledAction</code> object that describes the properties of a scheduled action.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateScheduledActionResponse:
    out: CreateScheduledActionResponse = {}  # type: ignore[typeddict-item]
    if data.get("scheduledAction") is not None:
        import capo_redshift_serverless.types.scheduled_action_response

        out["scheduled_action"] = (
            capo_redshift_serverless.types.scheduled_action_response._deserialize_aws_json_1_1(
                data["scheduledAction"]
            )
        )
    return out
