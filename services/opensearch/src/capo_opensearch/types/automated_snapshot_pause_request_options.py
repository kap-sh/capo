"""Generated from Smithy shape ``com.amazonaws.opensearch#AutomatedSnapshotPauseRequestOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.boolean
    import capo_opensearch.types.timestamp


class AutomatedSnapshotPauseRequestOptions(TypedDict, closed=True):
    enabled: "capo_opensearch.types.boolean.Boolean"
    """<p>Whether to enable or disable automated snapshot pause for the domain.</p>"""
    start_time: NotRequired["capo_opensearch.types.timestamp.Timestamp"]
    """<p>The timestamp at which the automated snapshot pause should begin.</p>"""
    end_time: NotRequired["capo_opensearch.types.timestamp.Timestamp"]
    """<p>The timestamp at which the automated snapshot pause should end. The maximum allowed duration between <code>StartTime</code> and <code>EndTime</code> is 3 days.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AutomatedSnapshotPauseRequestOptions) -> dict:
    out: dict = {}
    out["Enabled"] = value["enabled"]
    if "start_time" in value:
        import capo_opensearch.types.timestamp

        out["StartTime"] = capo_opensearch.types.timestamp._serialize_json(
            value["start_time"]
        )
    if "end_time" in value:
        import capo_opensearch.types.timestamp

        out["EndTime"] = capo_opensearch.types.timestamp._serialize_json(
            value["end_time"]
        )
    return out
