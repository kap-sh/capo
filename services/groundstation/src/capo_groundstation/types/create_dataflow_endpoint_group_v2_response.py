"""Generated from Smithy shape ``com.amazonaws.groundstation#CreateDataflowEndpointGroupV2Response``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_groundstation.types.uuid


class CreateDataflowEndpointGroupV2Response(TypedDict, closed=True):
    dataflow_endpoint_group_id: NotRequired["capo_groundstation.types.uuid.Uuid"]
    """<p>Dataflow endpoint group ID</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateDataflowEndpointGroupV2Response:
    out: CreateDataflowEndpointGroupV2Response = {}  # type: ignore[typeddict-item]
    if data.get("dataflowEndpointGroupId") is not None:
        out["dataflow_endpoint_group_id"] = data["dataflowEndpointGroupId"]
    return out
