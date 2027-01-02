"""Generated from Smithy shape ``com.amazonaws.datazone#ResultItem``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_datazone.errors import DeserializationError
from capo_datazone.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_datazone.types.lineage_node_item


class ResultItemLineageNodeMember(TypedDict, closed=True):
    lineageNode: "capo_datazone.types.lineage_node_item.LineageNodeItem"


ResultItem: TypeAlias = ResultItemLineageNodeMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResultItem:
    if data.get("lineageNode") is not None:
        import capo_datazone.types.lineage_node_item

        return {
            "lineageNode": capo_datazone.types.lineage_node_item._deserialize_json(
                data["lineageNode"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ResultItem: no recognized variant key")


def _redact_sensitive(value: ResultItem) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "lineageNode" in value:
        import capo_datazone.types.lineage_node_item

        out["lineageNode"] = capo_datazone.types.lineage_node_item._redact_sensitive(
            value["lineageNode"]
        )
    return out
