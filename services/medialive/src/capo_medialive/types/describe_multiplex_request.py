"""Generated from Smithy shape ``com.amazonaws.medialive#DescribeMultiplexRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string


class DescribeMultiplexRequest(TypedDict, closed=True):
    multiplex_id: "capo_medialive.types.__string.__string"
    """The ID of the multiplex."""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeMultiplexRequest) -> dict:
    out: dict = {}
    return out
