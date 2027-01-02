"""Generated from Smithy shape ``com.amazonaws.medialive#DescribeClusterRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string


class DescribeClusterRequest(TypedDict, closed=True):
    cluster_id: "capo_medialive.types.__string.__string"
    """The ID of the cluster."""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeClusterRequest) -> dict:
    out: dict = {}
    return out
