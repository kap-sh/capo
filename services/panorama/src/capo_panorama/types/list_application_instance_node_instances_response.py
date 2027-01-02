"""Generated from Smithy shape ``com.amazonaws.panorama#ListApplicationInstanceNodeInstancesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_panorama.types.next_token
    import capo_panorama.types.node_instances


class ListApplicationInstanceNodeInstancesResponse(TypedDict, closed=True):
    node_instances: NotRequired["capo_panorama.types.node_instances.NodeInstances"]
    """<p>A list of node instances.</p>"""
    next_token: NotRequired["capo_panorama.types.next_token.NextToken"]
    """<p>A pagination token that's included if more results are available.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListApplicationInstanceNodeInstancesResponse:
    out: ListApplicationInstanceNodeInstancesResponse = {}  # type: ignore[typeddict-item]
    if data.get("NodeInstances") is not None:
        import capo_panorama.types.node_instances

        out["node_instances"] = capo_panorama.types.node_instances._deserialize_json(
            data["NodeInstances"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
