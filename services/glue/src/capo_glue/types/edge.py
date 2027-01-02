"""Generated from Smithy shape ``com.amazonaws.glue#Edge``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.name_string


class Edge(TypedDict, closed=True):
    source_id: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The unique of the node within the workflow where the edge starts.</p>"""
    destination_id: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The unique of the node within the workflow where the edge ends.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Edge:
    out: Edge = {}  # type: ignore[typeddict-item]
    if data.get("SourceId") is not None:
        out["source_id"] = data["SourceId"]
    if data.get("DestinationId") is not None:
        out["destination_id"] = data["DestinationId"]
    return out
