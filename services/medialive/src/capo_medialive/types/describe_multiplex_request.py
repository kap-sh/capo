"""Generated from Smithy shape ``com.amazonaws.medialive#DescribeMultiplexRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string


class DescribeMultiplexRequest(TypedDict, closed=True):
    multiplex_id: "capo_medialive.types.__string.__string"
    """The ID of the multiplex."""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeMultiplexRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeMultiplexRequest:
    out: DescribeMultiplexRequest = {}  # type: ignore[typeddict-item]
    if data.get("MultiplexId") is not None:
        out["multiplex_id"] = data["MultiplexId"]
    else:
        out["multiplex_id"] = ""
    return out
