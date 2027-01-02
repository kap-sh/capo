"""Generated from Smithy shape ``com.amazonaws.wafv2#EventTimelineEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.api_pattern_list
    import capo_wafv2.types.confidence
    import capo_wafv2.types.label_name
    import capo_wafv2.types.timestamp


class EventTimelineEntry(TypedDict, closed=True):
    change_time: NotRequired["capo_wafv2.types.timestamp.Timestamp"]
    """<p>The time of the change.</p>"""
    label: NotRequired["capo_wafv2.types.label_name.LabelName"]
    """<p>The fully qualified name of the label that was assigned to the event at the time of the change.</p>"""
    confidence: NotRequired["capo_wafv2.types.confidence.Confidence"]
    """<p>The confidence level of the event detection at the time of the change: <code>LOW</code>, <code>MEDIUM</code>, or <code>HIGH</code>.</p>"""
    api_patterns: NotRequired["capo_wafv2.types.api_pattern_list.ApiPatternList"]
    """<p>The API patterns that the event involved at the time of the change.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EventTimelineEntry:
    out: EventTimelineEntry = {}  # type: ignore[typeddict-item]
    if data.get("ChangeTime") is not None:
        import capo_wafv2.types.timestamp

        out["change_time"] = capo_wafv2.types.timestamp._deserialize_aws_json_1_1(
            data["ChangeTime"]
        )
    if data.get("Label") is not None:
        out["label"] = data["Label"]
    if data.get("Confidence") is not None:
        import capo_wafv2.types.confidence

        out["confidence"] = capo_wafv2.types.confidence._deserialize_aws_json_1_1(
            data["Confidence"]
        )
    if data.get("ApiPatterns") is not None:
        import capo_wafv2.types.api_pattern_list

        out["api_patterns"] = (
            capo_wafv2.types.api_pattern_list._deserialize_aws_json_1_1(
                data["ApiPatterns"]
            )
        )
    return out
