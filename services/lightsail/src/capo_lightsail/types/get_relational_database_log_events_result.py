"""Generated from Smithy shape ``com.amazonaws.lightsail#GetRelationalDatabaseLogEventsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.log_event_list
    import capo_lightsail.types.string


class GetRelationalDatabaseLogEventsResult(TypedDict, closed=True):
    resource_log_events: NotRequired["capo_lightsail.types.log_event_list.LogEventList"]
    """<p>An object describing the result of your get relational database log events request.</p>"""
    next_backward_token: NotRequired["capo_lightsail.types.string.string"]
    """<p>A token used for advancing to the previous page of results from your get relational database log events request.</p>"""
    next_forward_token: NotRequired["capo_lightsail.types.string.string"]
    """<p>A token used for advancing to the next page of results from your get relational database log events request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetRelationalDatabaseLogEventsResult:
    out: GetRelationalDatabaseLogEventsResult = {}  # type: ignore[typeddict-item]
    if data.get("resourceLogEvents") is not None:
        import capo_lightsail.types.log_event_list

        out["resource_log_events"] = (
            capo_lightsail.types.log_event_list._deserialize_aws_json_1_1(
                data["resourceLogEvents"]
            )
        )
    if data.get("nextBackwardToken") is not None:
        out["next_backward_token"] = data["nextBackwardToken"]
    if data.get("nextForwardToken") is not None:
        out["next_forward_token"] = data["nextForwardToken"]
    return out
