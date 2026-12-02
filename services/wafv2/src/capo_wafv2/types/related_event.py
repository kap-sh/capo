"""Generated from Smithy shape ``com.amazonaws.wafv2#RelatedEvent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.api_pattern_list
    import capo_wafv2.types.category_string
    import capo_wafv2.types.confidence
    import capo_wafv2.types.entity_id
    import capo_wafv2.types.label_name
    import capo_wafv2.types.timestamp


class RelatedEvent(TypedDict, closed=True):
    event_id: NotRequired["capo_wafv2.types.entity_id.EntityId"]
    """<p>The unique identifier of the event. You provide this to <a>GetEvent</a> to retrieve the details of the event.</p>"""
    start_time: NotRequired["capo_wafv2.types.timestamp.Timestamp"]
    """<p>The time when the event started.</p>"""
    label: NotRequired["capo_wafv2.types.label_name.LabelName"]
    """<p>The fully qualified name of the label that WAF assigned to the event.</p>"""
    category: NotRequired["capo_wafv2.types.category_string.CategoryString"]
    """<p>The API security threat category of the event. For example, <code>API2:2023</code>.</p>"""
    confidence: NotRequired["capo_wafv2.types.confidence.Confidence"]
    """<p>The confidence level of the event detection: <code>LOW</code>, <code>MEDIUM</code>, or <code>HIGH</code>.</p>"""
    api_patterns: NotRequired["capo_wafv2.types.api_pattern_list.ApiPatternList"]
    """<p>The API patterns that the event involves.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: RelatedEvent) -> dict:
    out: dict = {}
    if "event_id" in value:
        out["EventId"] = value["event_id"]
    if "start_time" in value:
        import capo_wafv2.types.timestamp

        out["StartTime"] = capo_wafv2.types.timestamp.serialize_aws_json_1_1(
            value["start_time"]
        )
    if "label" in value:
        out["Label"] = value["label"]
    if "category" in value:
        out["Category"] = value["category"]
    if "confidence" in value:
        import capo_wafv2.types.confidence

        out["Confidence"] = capo_wafv2.types.confidence.serialize_aws_json_1_1(
            value["confidence"]
        )
    if "api_patterns" in value:
        import capo_wafv2.types.api_pattern_list

        out["ApiPatterns"] = capo_wafv2.types.api_pattern_list.serialize_aws_json_1_1(
            value["api_patterns"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> RelatedEvent:
    out: RelatedEvent = {}  # type: ignore[typeddict-item]
    if data.get("EventId") is not None:
        out["event_id"] = data["EventId"]
    if data.get("StartTime") is not None:
        import capo_wafv2.types.timestamp

        out["start_time"] = capo_wafv2.types.timestamp.deserialize_aws_json_1_1(
            data["StartTime"]
        )
    if data.get("Label") is not None:
        out["label"] = data["Label"]
    if data.get("Category") is not None:
        out["category"] = data["Category"]
    if data.get("Confidence") is not None:
        import capo_wafv2.types.confidence

        out["confidence"] = capo_wafv2.types.confidence.deserialize_aws_json_1_1(
            data["Confidence"]
        )
    if data.get("ApiPatterns") is not None:
        import capo_wafv2.types.api_pattern_list

        out["api_patterns"] = (
            capo_wafv2.types.api_pattern_list.deserialize_aws_json_1_1(
                data["ApiPatterns"]
            )
        )
    return out
