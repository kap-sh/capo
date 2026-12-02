"""Generated from Smithy shape ``com.amazonaws.wafv2#EventDetailSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.api_security_event_detail
    import capo_wafv2.types.entity_id
    import capo_wafv2.types.event_category
    import capo_wafv2.types.event_status
    import capo_wafv2.types.resource_arn
    import capo_wafv2.types.timestamp


class EventDetailSummary(TypedDict, closed=True):
    event_id: "capo_wafv2.types.entity_id.EntityId"
    """<p>The unique identifier of the event. You provide this to <a>GetEvent</a> to retrieve the details of the event.</p>"""
    event_status: NotRequired["capo_wafv2.types.event_status.EventStatus"]
    """<p>The current status of the event.</p>"""
    event_category: NotRequired["capo_wafv2.types.event_category.EventCategory"]
    """<p>The category of the event. The only supported value is <code>API_SECURITY</code>.</p>"""
    start_time: NotRequired["capo_wafv2.types.timestamp.Timestamp"]
    """<p>The time when the event started.</p>"""
    last_updated_time: NotRequired["capo_wafv2.types.timestamp.Timestamp"]
    """<p>The time when the event was last updated.</p>"""
    end_time: NotRequired["capo_wafv2.types.timestamp.Timestamp"]
    """<p>The time when the event ended. This is not populated while the event is ongoing.</p>"""
    resource_arn: NotRequired["capo_wafv2.types.resource_arn.ResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the protected resource that the event is associated with.</p>"""
    web_acl_arn: NotRequired["capo_wafv2.types.resource_arn.ResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the web ACL that the event is associated with.</p>"""
    api_security_event_detail: NotRequired[
        "capo_wafv2.types.api_security_event_detail.ApiSecurityEventDetail"
    ]
    """<p>The API security details of the event, such as the label, category, confidence, API patterns, and event actors.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: EventDetailSummary) -> dict:
    out: dict = {}
    out["EventId"] = value["event_id"]
    if "event_status" in value:
        import capo_wafv2.types.event_status

        out["EventStatus"] = capo_wafv2.types.event_status.serialize_aws_json_1_1(
            value["event_status"]
        )
    if "event_category" in value:
        import capo_wafv2.types.event_category

        out["EventCategory"] = capo_wafv2.types.event_category.serialize_aws_json_1_1(
            value["event_category"]
        )
    if "start_time" in value:
        import capo_wafv2.types.timestamp

        out["StartTime"] = capo_wafv2.types.timestamp.serialize_aws_json_1_1(
            value["start_time"]
        )
    if "last_updated_time" in value:
        import capo_wafv2.types.timestamp

        out["LastUpdatedTime"] = capo_wafv2.types.timestamp.serialize_aws_json_1_1(
            value["last_updated_time"]
        )
    if "end_time" in value:
        import capo_wafv2.types.timestamp

        out["EndTime"] = capo_wafv2.types.timestamp.serialize_aws_json_1_1(
            value["end_time"]
        )
    if "resource_arn" in value:
        out["ResourceArn"] = value["resource_arn"]
    if "web_acl_arn" in value:
        out["WebAclArn"] = value["web_acl_arn"]
    if "api_security_event_detail" in value:
        import capo_wafv2.types.api_security_event_detail

        out["ApiSecurityEventDetail"] = (
            capo_wafv2.types.api_security_event_detail.serialize_aws_json_1_1(
                value["api_security_event_detail"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> EventDetailSummary:
    out: EventDetailSummary = {}  # type: ignore[typeddict-item]
    if data.get("EventId") is not None:
        out["event_id"] = data["EventId"]
    else:
        out["event_id"] = ""
    if data.get("EventStatus") is not None:
        import capo_wafv2.types.event_status

        out["event_status"] = capo_wafv2.types.event_status.deserialize_aws_json_1_1(
            data["EventStatus"]
        )
    if data.get("EventCategory") is not None:
        import capo_wafv2.types.event_category

        out["event_category"] = (
            capo_wafv2.types.event_category.deserialize_aws_json_1_1(
                data["EventCategory"]
            )
        )
    if data.get("StartTime") is not None:
        import capo_wafv2.types.timestamp

        out["start_time"] = capo_wafv2.types.timestamp.deserialize_aws_json_1_1(
            data["StartTime"]
        )
    if data.get("LastUpdatedTime") is not None:
        import capo_wafv2.types.timestamp

        out["last_updated_time"] = capo_wafv2.types.timestamp.deserialize_aws_json_1_1(
            data["LastUpdatedTime"]
        )
    if data.get("EndTime") is not None:
        import capo_wafv2.types.timestamp

        out["end_time"] = capo_wafv2.types.timestamp.deserialize_aws_json_1_1(
            data["EndTime"]
        )
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    if data.get("WebAclArn") is not None:
        out["web_acl_arn"] = data["WebAclArn"]
    if data.get("ApiSecurityEventDetail") is not None:
        import capo_wafv2.types.api_security_event_detail

        out["api_security_event_detail"] = (
            capo_wafv2.types.api_security_event_detail.deserialize_aws_json_1_1(
                data["ApiSecurityEventDetail"]
            )
        )
    return out
