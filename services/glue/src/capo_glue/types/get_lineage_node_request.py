"""Generated from Smithy shape ``com.amazonaws.glue#GetLineageNodeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.lineage_node_identifier


class GetLineageNodeRequest(TypedDict, closed=True):
    identifier: "capo_glue.types.lineage_node_identifier.LineageNodeIdentifier"
    """<p>The identifier of the lineage node that you want to get. Both a lineage node identifier and the <code>SourceIdentifier</code> of the lineage node are supported.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GetLineageNodeRequest) -> dict:
    out: dict = {}
    out["Identifier"] = value["identifier"]
    return out


def deserialize_aws_json_1_1(data: dict) -> GetLineageNodeRequest:
    out: GetLineageNodeRequest = {}  # type: ignore[typeddict-item]
    if data.get("Identifier") is not None:
        out["identifier"] = data["Identifier"]
    else:
        out["identifier"] = ""
    return out
