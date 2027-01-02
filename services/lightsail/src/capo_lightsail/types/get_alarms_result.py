"""Generated from Smithy shape ``com.amazonaws.lightsail#GetAlarmsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.alarms_list
    import capo_lightsail.types.string


class GetAlarmsResult(TypedDict, closed=True):
    alarms: NotRequired["capo_lightsail.types.alarms_list.AlarmsList"]
    """<p>An array of objects that describe the alarms.</p>"""
    next_page_token: NotRequired["capo_lightsail.types.string.string"]
    """<p>The token to advance to the next page of results from your request.</p> <p>A next page token is not returned if there are no more results to display.</p> <p>To get the next page of results, perform another <code>GetAlarms</code> request and specify the next page token using the <code>pageToken</code> parameter.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetAlarmsResult:
    out: GetAlarmsResult = {}  # type: ignore[typeddict-item]
    if data.get("alarms") is not None:
        import capo_lightsail.types.alarms_list

        out["alarms"] = capo_lightsail.types.alarms_list._deserialize_aws_json_1_1(
            data["alarms"]
        )
    if data.get("nextPageToken") is not None:
        out["next_page_token"] = data["nextPageToken"]
    return out
