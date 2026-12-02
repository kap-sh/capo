"""Generated from Smithy shape ``com.amazonaws.wafv2#ApiSecurityEventDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.api_pattern_list
    import capo_wafv2.types.category_string
    import capo_wafv2.types.confidence
    import capo_wafv2.types.event_actor_reference_list
    import capo_wafv2.types.event_timeline_entry_list
    import capo_wafv2.types.label_name


class ApiSecurityEventDetail(TypedDict, closed=True):
    label: NotRequired["capo_wafv2.types.label_name.LabelName"]
    """<p>The fully qualified name of the label that WAF assigned to the event. For example, <code>awswaf:managed:aws:api-security:credential-stuffing-high</code>.</p>"""
    category: NotRequired["capo_wafv2.types.category_string.CategoryString"]
    """<p>The API security threat category of the event. For example, <code>API2:2023</code>.</p>"""
    confidence: NotRequired["capo_wafv2.types.confidence.Confidence"]
    """<p>The confidence level of the event detection: <code>LOW</code>, <code>MEDIUM</code>, or <code>HIGH</code>.</p>"""
    api_patterns: NotRequired["capo_wafv2.types.api_pattern_list.ApiPatternList"]
    """<p>The API patterns that the event involves. The list contains up to 20 API patterns.</p>"""
    event_actors: NotRequired[
        "capo_wafv2.types.event_actor_reference_list.EventActorReferenceList"
    ]
    """<p>The event actors that are associated with the event. The list contains up to 20 event actors. To retrieve the details of an event actor, provide its <code>EventActorId</code> to <a>GetEventActor</a>.</p>"""
    timeline: NotRequired[
        "capo_wafv2.types.event_timeline_entry_list.EventTimelineEntryList"
    ]
    """<p>The changes to the event's label, confidence, and API patterns over time, ordered from oldest to newest. The list contains up to 32 entries.</p> <p>For <a>ListEvents</a> and <a>ListEventsByWebACL</a>, this is returned only if you specify <code>TIMELINE</code> in the request <code>Include</code> setting.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ApiSecurityEventDetail) -> dict:
    out: dict = {}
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
    if "event_actors" in value:
        import capo_wafv2.types.event_actor_reference_list

        out["EventActors"] = (
            capo_wafv2.types.event_actor_reference_list.serialize_aws_json_1_1(
                value["event_actors"]
            )
        )
    if "timeline" in value:
        import capo_wafv2.types.event_timeline_entry_list

        out["Timeline"] = (
            capo_wafv2.types.event_timeline_entry_list.serialize_aws_json_1_1(
                value["timeline"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> ApiSecurityEventDetail:
    out: ApiSecurityEventDetail = {}  # type: ignore[typeddict-item]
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
    if data.get("EventActors") is not None:
        import capo_wafv2.types.event_actor_reference_list

        out["event_actors"] = (
            capo_wafv2.types.event_actor_reference_list.deserialize_aws_json_1_1(
                data["EventActors"]
            )
        )
    if data.get("Timeline") is not None:
        import capo_wafv2.types.event_timeline_entry_list

        out["timeline"] = (
            capo_wafv2.types.event_timeline_entry_list.deserialize_aws_json_1_1(
                data["Timeline"]
            )
        )
    return out
