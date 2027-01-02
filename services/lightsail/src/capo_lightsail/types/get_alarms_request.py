"""Generated from Smithy shape ``com.amazonaws.lightsail#GetAlarmsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.resource_name
    import capo_lightsail.types.string


class GetAlarmsRequest(TypedDict, closed=True):
    alarm_name: NotRequired["capo_lightsail.types.resource_name.ResourceName"]
    """<p>The name of the alarm.</p> <p>Specify an alarm name to return information about a specific alarm.</p>"""
    page_token: NotRequired["capo_lightsail.types.string.string"]
    """<p>The token to advance to the next page of results from your request.</p> <p>To get a page token, perform an initial <code>GetAlarms</code> request. If your results are paginated, the response will return a next page token that you can specify as the page token in a subsequent request.</p>"""
    monitored_resource_name: NotRequired[
        "capo_lightsail.types.resource_name.ResourceName"
    ]
    """<p>The name of the Lightsail resource being monitored by the alarm.</p> <p>Specify a monitored resource name to return information about all alarms for a specific resource.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetAlarmsRequest) -> dict:
    out: dict = {}
    if "alarm_name" in value:
        out["alarmName"] = value["alarm_name"]
    if "page_token" in value:
        out["pageToken"] = value["page_token"]
    if "monitored_resource_name" in value:
        out["monitoredResourceName"] = value["monitored_resource_name"]
    return out
