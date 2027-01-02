"""Generated from Smithy shape ``com.amazonaws.datazone#LineageNodeReference``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_datazone.types.lineage_node_id


class LineageNodeReference(TypedDict, closed=True):
    id: NotRequired["capo_datazone.types.lineage_node_id.LineageNodeId"]
    """<p>The ID of the data lineage node.</p>"""
    event_timestamp: NotRequired["datetime.datetime"]
    """<p>The event timestamp of the data lineage node.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LineageNodeReference:
    out: LineageNodeReference = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("eventTimestamp") is not None:
        import capo_datazone.types._prelude.timestamp

        out["event_timestamp"] = (
            capo_datazone.types._prelude.timestamp._deserialize_json(
                data["eventTimestamp"]
            )
        )
    return out
