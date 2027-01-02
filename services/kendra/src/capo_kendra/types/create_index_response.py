"""Generated from Smithy shape ``com.amazonaws.kendra#CreateIndexResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.index_id


class CreateIndexResponse(TypedDict, closed=True):
    id: NotRequired["capo_kendra.types.index_id.IndexId"]
    """<p>The identifier of the index. Use this identifier when you query an index, set up a data source, or index a document.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateIndexResponse:
    out: CreateIndexResponse = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    return out
