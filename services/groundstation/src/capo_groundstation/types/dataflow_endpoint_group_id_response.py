"""Generated from Smithy shape ``com.amazonaws.groundstation#DataflowEndpointGroupIdResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_groundstation.types.uuid


class DataflowEndpointGroupIdResponse(TypedDict, closed=True):
    dataflow_endpoint_group_id: NotRequired["capo_groundstation.types.uuid.Uuid"]
    """<p>UUID of a dataflow endpoint group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DataflowEndpointGroupIdResponse:
    out: DataflowEndpointGroupIdResponse = {}  # type: ignore[typeddict-item]
    if data.get("dataflowEndpointGroupId") is not None:
        out["dataflow_endpoint_group_id"] = data["dataflowEndpointGroupId"]
    return out
