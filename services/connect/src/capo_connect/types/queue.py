"""Generated from Smithy shape ``com.amazonaws.connect#Queue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.common_name_length127
    import capo_connect.types.hours_of_operation_id
    import capo_connect.types.outbound_caller_config
    import capo_connect.types.outbound_email_config
    import capo_connect.types.queue_description
    import capo_connect.types.queue_id
    import capo_connect.types.queue_max_contacts
    import capo_connect.types.queue_status
    import capo_connect.types.region_name
    import capo_connect.types.tag_map
    import capo_connect.types.timestamp


class Queue(TypedDict, closed=True):
    name: NotRequired["capo_connect.types.common_name_length127.CommonNameLength127"]
    """<p>The name of the queue.</p>"""
    queue_arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) for the queue.</p>"""
    queue_id: NotRequired["capo_connect.types.queue_id.QueueId"]
    """<p>The identifier for the queue.</p>"""
    description: NotRequired["capo_connect.types.queue_description.QueueDescription"]
    """<p>The description of the queue.</p>"""
    outbound_caller_config: NotRequired[
        "capo_connect.types.outbound_caller_config.OutboundCallerConfig"
    ]
    """<p>The outbound caller ID name, number, and outbound whisper flow.</p>"""
    outbound_email_config: NotRequired[
        "capo_connect.types.outbound_email_config.OutboundEmailConfig"
    ]
    """<p>The outbound email address ID for a specified queue.</p>"""
    hours_of_operation_id: NotRequired[
        "capo_connect.types.hours_of_operation_id.HoursOfOperationId"
    ]
    """<p>The identifier for the hours of operation.</p>"""
    max_contacts: NotRequired["capo_connect.types.queue_max_contacts.QueueMaxContacts"]
    """<p>The maximum number of contacts that can be in the queue before it is considered full.</p>"""
    status: NotRequired["capo_connect.types.queue_status.QueueStatus"]
    """<p>The status of the queue.</p>"""
    tags: NotRequired["capo_connect.types.tag_map.TagMap"]
    """<p>The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1", "key2":"value2"} }.</p>"""
    last_modified_time: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp when this resource was last modified.</p>"""
    last_modified_region: NotRequired["capo_connect.types.region_name.RegionName"]
    """<p>The Amazon Web Services Region where this resource was last modified.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Queue:
    out: Queue = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("QueueArn") is not None:
        out["queue_arn"] = data["QueueArn"]
    if data.get("QueueId") is not None:
        out["queue_id"] = data["QueueId"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("OutboundCallerConfig") is not None:
        import capo_connect.types.outbound_caller_config

        out["outbound_caller_config"] = (
            capo_connect.types.outbound_caller_config._deserialize_json(
                data["OutboundCallerConfig"]
            )
        )
    if data.get("OutboundEmailConfig") is not None:
        import capo_connect.types.outbound_email_config

        out["outbound_email_config"] = (
            capo_connect.types.outbound_email_config._deserialize_json(
                data["OutboundEmailConfig"]
            )
        )
    if data.get("HoursOfOperationId") is not None:
        out["hours_of_operation_id"] = data["HoursOfOperationId"]
    if data.get("MaxContacts") is not None:
        out["max_contacts"] = data["MaxContacts"]
    if data.get("Status") is not None:
        import capo_connect.types.queue_status

        out["status"] = capo_connect.types.queue_status._deserialize_json(
            data["Status"]
        )
    if data.get("Tags") is not None:
        import capo_connect.types.tag_map

        out["tags"] = capo_connect.types.tag_map._deserialize_json(data["Tags"])
    if data.get("LastModifiedTime") is not None:
        import capo_connect.types.timestamp

        out["last_modified_time"] = capo_connect.types.timestamp._deserialize_json(
            data["LastModifiedTime"]
        )
    if data.get("LastModifiedRegion") is not None:
        out["last_modified_region"] = data["LastModifiedRegion"]
    return out
