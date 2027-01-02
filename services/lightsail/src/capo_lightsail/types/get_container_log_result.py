"""Generated from Smithy shape ``com.amazonaws.lightsail#GetContainerLogResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.container_service_log_event_list
    import capo_lightsail.types.string


class GetContainerLogResult(TypedDict, closed=True):
    log_events: NotRequired[
        "capo_lightsail.types.container_service_log_event_list.ContainerServiceLogEventList"
    ]
    """<p>An array of objects that describe the log events of a container.</p>"""
    next_page_token: NotRequired["capo_lightsail.types.string.string"]
    """<p>The token to advance to the next page of results from your request.</p> <p>A next page token is not returned if there are no more results to display.</p> <p>To get the next page of results, perform another <code>GetContainerLog</code> request and specify the next page token using the <code>pageToken</code> parameter.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetContainerLogResult:
    out: GetContainerLogResult = {}  # type: ignore[typeddict-item]
    if data.get("logEvents") is not None:
        import capo_lightsail.types.container_service_log_event_list

        out["log_events"] = (
            capo_lightsail.types.container_service_log_event_list._deserialize_aws_json_1_1(
                data["logEvents"]
            )
        )
    if data.get("nextPageToken") is not None:
        out["next_page_token"] = data["nextPageToken"]
    return out
