"""Generated from Smithy shape ``com.amazonaws.opensearch#Insight``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.boolean
    import capo_opensearch.types.guid
    import capo_opensearch.types.insight_priority_level
    import capo_opensearch.types.insight_status
    import capo_opensearch.types.insight_type
    import capo_opensearch.types.string
    import capo_opensearch.types.update_timestamp


class Insight(TypedDict, closed=True):
    insight_id: NotRequired["capo_opensearch.types.guid.GUID"]
    """<p>The unique identifier of the insight.</p>"""
    display_name: NotRequired["capo_opensearch.types.string.String"]
    """<p>The display name of the insight.</p>"""
    type: NotRequired["capo_opensearch.types.insight_type.InsightType"]
    """<p>The type of the insight. Possible values are <code>EVENT</code> and <code>RECOMMENDATION</code>.</p>"""
    priority: NotRequired[
        "capo_opensearch.types.insight_priority_level.InsightPriorityLevel"
    ]
    """<p>The priority level of the insight. Possible values are <code>CRITICAL</code>, <code>HIGH</code>, <code>MEDIUM</code>, and <code>LOW</code>.</p>"""
    status: NotRequired["capo_opensearch.types.insight_status.InsightStatus"]
    """<p>The current status of the insight. Possible values are <code>ACTIVE</code>, <code>RESOLVED</code>, and <code>DISMISSED</code>.</p>"""
    creation_time: NotRequired["capo_opensearch.types.update_timestamp.UpdateTimestamp"]
    """<p>The timestamp when the insight was created, in epoch milliseconds.</p>"""
    update_time: NotRequired["capo_opensearch.types.update_timestamp.UpdateTimestamp"]
    """<p>The timestamp when the insight was last updated, in epoch milliseconds.</p>"""
    is_experimental: NotRequired["capo_opensearch.types.boolean.Boolean"]
    """<p>Indicates whether the insight is experimental.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Insight:
    out: Insight = {}  # type: ignore[typeddict-item]
    if data.get("InsightId") is not None:
        out["insight_id"] = data["InsightId"]
    if data.get("DisplayName") is not None:
        out["display_name"] = data["DisplayName"]
    if data.get("Type") is not None:
        import capo_opensearch.types.insight_type

        out["type"] = capo_opensearch.types.insight_type._deserialize_json(data["Type"])
    if data.get("Priority") is not None:
        import capo_opensearch.types.insight_priority_level

        out["priority"] = (
            capo_opensearch.types.insight_priority_level._deserialize_json(
                data["Priority"]
            )
        )
    if data.get("Status") is not None:
        import capo_opensearch.types.insight_status

        out["status"] = capo_opensearch.types.insight_status._deserialize_json(
            data["Status"]
        )
    if data.get("CreationTime") is not None:
        import capo_opensearch.types.update_timestamp

        out["creation_time"] = capo_opensearch.types.update_timestamp._deserialize_json(
            data["CreationTime"]
        )
    if data.get("UpdateTime") is not None:
        import capo_opensearch.types.update_timestamp

        out["update_time"] = capo_opensearch.types.update_timestamp._deserialize_json(
            data["UpdateTime"]
        )
    if data.get("IsExperimental") is not None:
        out["is_experimental"] = data["IsExperimental"]
    return out
