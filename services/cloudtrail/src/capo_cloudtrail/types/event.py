"""Generated from Smithy shape ``com.amazonaws.cloudtrail#Event``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.date
    import capo_cloudtrail.types.resource_list
    import capo_cloudtrail.types.string


class Event(TypedDict, closed=True):
    event_id: NotRequired["capo_cloudtrail.types.string.String"]
    """<p>The CloudTrail ID of the event returned.</p>"""
    event_name: NotRequired["capo_cloudtrail.types.string.String"]
    """<p>The name of the event returned.</p>"""
    read_only: NotRequired["capo_cloudtrail.types.string.String"]
    """<p>Information about whether the event is a write event or a read event. </p>"""
    access_key_id: NotRequired["capo_cloudtrail.types.string.String"]
    """<p>The Amazon Web Services access key ID that was used to sign the request. If the request was made with temporary security credentials, this is the access key ID of the temporary credentials.</p>"""
    event_time: NotRequired["capo_cloudtrail.types.date.Date"]
    """<p>The date and time of the event returned.</p>"""
    event_source: NotRequired["capo_cloudtrail.types.string.String"]
    """<p>The Amazon Web Services service to which the request was made.</p>"""
    username: NotRequired["capo_cloudtrail.types.string.String"]
    """<p>A user name or role name of the requester that called the API in the event returned.</p>"""
    resources: NotRequired["capo_cloudtrail.types.resource_list.ResourceList"]
    """<p>A list of resources referenced by the event returned.</p>"""
    cloud_trail_event: NotRequired["capo_cloudtrail.types.string.String"]
    """<p>A JSON string that contains a representation of the event returned.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Event:
    out: Event = {}  # type: ignore[typeddict-item]
    if data.get("EventId") is not None:
        out["event_id"] = data["EventId"]
    if data.get("EventName") is not None:
        out["event_name"] = data["EventName"]
    if data.get("ReadOnly") is not None:
        out["read_only"] = data["ReadOnly"]
    if data.get("AccessKeyId") is not None:
        out["access_key_id"] = data["AccessKeyId"]
    if data.get("EventTime") is not None:
        import capo_cloudtrail.types.date

        out["event_time"] = capo_cloudtrail.types.date._deserialize_aws_json_1_1(
            data["EventTime"]
        )
    if data.get("EventSource") is not None:
        out["event_source"] = data["EventSource"]
    if data.get("Username") is not None:
        out["username"] = data["Username"]
    if data.get("Resources") is not None:
        import capo_cloudtrail.types.resource_list

        out["resources"] = (
            capo_cloudtrail.types.resource_list._deserialize_aws_json_1_1(
                data["Resources"]
            )
        )
    if data.get("CloudTrailEvent") is not None:
        out["cloud_trail_event"] = data["CloudTrailEvent"]
    return out
