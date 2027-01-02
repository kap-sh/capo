"""Generated from Smithy shape ``com.amazonaws.groundstation#DataflowEndpointListItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_groundstation.types.dataflow_endpoint_group_arn
    import capo_groundstation.types.uuid


class DataflowEndpointListItem(TypedDict, closed=True):
    dataflow_endpoint_group_id: NotRequired["capo_groundstation.types.uuid.Uuid"]
    """<p>UUID of a dataflow endpoint group.</p>"""
    dataflow_endpoint_group_arn: NotRequired[
        "capo_groundstation.types.dataflow_endpoint_group_arn.DataflowEndpointGroupArn"
    ]
    """<p>ARN of a dataflow endpoint group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DataflowEndpointListItem:
    out: DataflowEndpointListItem = {}  # type: ignore[typeddict-item]
    if data.get("dataflowEndpointGroupId") is not None:
        out["dataflow_endpoint_group_id"] = data["dataflowEndpointGroupId"]
    if data.get("dataflowEndpointGroupArn") is not None:
        out["dataflow_endpoint_group_arn"] = data["dataflowEndpointGroupArn"]
    return out
