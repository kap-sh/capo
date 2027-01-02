"""Generated from Smithy shape ``com.amazonaws.datazone#SearchTypesResultItem``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_datazone.errors import DeserializationError
from capo_datazone.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_datazone.types.asset_type_item
    import capo_datazone.types.form_type_data
    import capo_datazone.types.lineage_node_type_item


class SearchTypesResultItemAssetTypeItemMember(TypedDict, closed=True):
    assetTypeItem: "capo_datazone.types.asset_type_item.AssetTypeItem"


class SearchTypesResultItemFormTypeItemMember(TypedDict, closed=True):
    formTypeItem: "capo_datazone.types.form_type_data.FormTypeData"


class SearchTypesResultItemLineageNodeTypeItemMember(TypedDict, closed=True):
    lineageNodeTypeItem: (
        "capo_datazone.types.lineage_node_type_item.LineageNodeTypeItem"
    )


SearchTypesResultItem: TypeAlias = (
    SearchTypesResultItemAssetTypeItemMember
    | SearchTypesResultItemFormTypeItemMember
    | SearchTypesResultItemLineageNodeTypeItemMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchTypesResultItem:
    if data.get("assetTypeItem") is not None:
        import capo_datazone.types.asset_type_item

        return {
            "assetTypeItem": capo_datazone.types.asset_type_item._deserialize_json(
                data["assetTypeItem"]
            )
        }
    elif data.get("formTypeItem") is not None:
        import capo_datazone.types.form_type_data

        return {
            "formTypeItem": capo_datazone.types.form_type_data._deserialize_json(
                data["formTypeItem"]
            )
        }
    elif data.get("lineageNodeTypeItem") is not None:
        import capo_datazone.types.lineage_node_type_item

        return {
            "lineageNodeTypeItem": capo_datazone.types.lineage_node_type_item._deserialize_json(
                data["lineageNodeTypeItem"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("SearchTypesResultItem: no recognized variant key")


def _redact_sensitive(value: SearchTypesResultItem) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "assetTypeItem" in value:
        import capo_datazone.types.asset_type_item

        out["assetTypeItem"] = capo_datazone.types.asset_type_item._redact_sensitive(
            value["assetTypeItem"]
        )
    if "formTypeItem" in value:
        import capo_datazone.types.form_type_data

        out["formTypeItem"] = capo_datazone.types.form_type_data._redact_sensitive(
            value["formTypeItem"]
        )
    if "lineageNodeTypeItem" in value:
        import capo_datazone.types.lineage_node_type_item

        out["lineageNodeTypeItem"] = (
            capo_datazone.types.lineage_node_type_item._redact_sensitive(
                value["lineageNodeTypeItem"]
            )
        )
    return out
