"""Generated from Smithy shape ``com.amazonaws.groundstation#DataflowDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_groundstation.types.destination
    import capo_groundstation.types.source
    import capo_groundstation.types.uuid


class DataflowDetail(TypedDict, closed=True):
    source: NotRequired["capo_groundstation.types.source.Source"]
    destination: NotRequired["capo_groundstation.types.destination.Destination"]
    error_message: NotRequired["str"]
    """<p>Error message for a dataflow.</p>"""
    dataflow_id: NotRequired["capo_groundstation.types.uuid.Uuid"]
    """<p>The UUID of the dataflow.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DataflowDetail:
    out: DataflowDetail = {}  # type: ignore[typeddict-item]
    if data.get("source") is not None:
        import capo_groundstation.types.source

        out["source"] = capo_groundstation.types.source._deserialize_json(
            data["source"]
        )
    if data.get("destination") is not None:
        import capo_groundstation.types.destination

        out["destination"] = capo_groundstation.types.destination._deserialize_json(
            data["destination"]
        )
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    if data.get("dataflowId") is not None:
        out["dataflow_id"] = data["dataflowId"]
    return out
