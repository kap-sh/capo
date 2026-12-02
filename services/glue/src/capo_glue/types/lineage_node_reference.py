"""Generated from Smithy shape ``com.amazonaws.glue#LineageNodeReference``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.lineage_node_id


class LineageNodeReference(TypedDict, closed=True):
    id: NotRequired["capo_glue.types.lineage_node_id.LineageNodeId"]
    """<p>The ID of the referenced lineage node.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: LineageNodeReference) -> dict:
    out: dict = {}
    if "id" in value:
        out["Id"] = value["id"]
    return out


def deserialize_aws_json_1_1(data: dict) -> LineageNodeReference:
    out: LineageNodeReference = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    return out
