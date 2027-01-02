"""Generated from Smithy shape ``com.amazonaws.odb#GetDbNodeOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_odb.types.db_node


class GetDbNodeOutput(TypedDict, closed=True):
    db_node: NotRequired["capo_odb.types.db_node.DbNode"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetDbNodeOutput:
    out: GetDbNodeOutput = {}  # type: ignore[typeddict-item]
    if data.get("dbNode") is not None:
        import capo_odb.types.db_node

        out["db_node"] = capo_odb.types.db_node._deserialize_aws_json_1_0(
            data["dbNode"]
        )
    return out
