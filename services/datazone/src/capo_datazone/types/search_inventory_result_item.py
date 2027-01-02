"""Generated from Smithy shape ``com.amazonaws.datazone#SearchInventoryResultItem``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_datazone.errors import DeserializationError
from capo_datazone.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_datazone.types.asset_item
    import capo_datazone.types.data_product_result_item
    import capo_datazone.types.glossary_item
    import capo_datazone.types.glossary_term_item


class SearchInventoryResultItemGlossaryItemMember(TypedDict, closed=True):
    glossaryItem: "capo_datazone.types.glossary_item.GlossaryItem"


class SearchInventoryResultItemGlossaryTermItemMember(TypedDict, closed=True):
    glossaryTermItem: "capo_datazone.types.glossary_term_item.GlossaryTermItem"


class SearchInventoryResultItemAssetItemMember(TypedDict, closed=True):
    assetItem: "capo_datazone.types.asset_item.AssetItem"


class SearchInventoryResultItemDataProductItemMember(TypedDict, closed=True):
    dataProductItem: (
        "capo_datazone.types.data_product_result_item.DataProductResultItem"
    )


SearchInventoryResultItem: TypeAlias = (
    SearchInventoryResultItemGlossaryItemMember
    | SearchInventoryResultItemGlossaryTermItemMember
    | SearchInventoryResultItemAssetItemMember
    | SearchInventoryResultItemDataProductItemMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchInventoryResultItem:
    if data.get("glossaryItem") is not None:
        import capo_datazone.types.glossary_item

        return {
            "glossaryItem": capo_datazone.types.glossary_item._deserialize_json(
                data["glossaryItem"]
            )
        }
    elif data.get("glossaryTermItem") is not None:
        import capo_datazone.types.glossary_term_item

        return {
            "glossaryTermItem": capo_datazone.types.glossary_term_item._deserialize_json(
                data["glossaryTermItem"]
            )
        }
    elif data.get("assetItem") is not None:
        import capo_datazone.types.asset_item

        return {
            "assetItem": capo_datazone.types.asset_item._deserialize_json(
                data["assetItem"]
            )
        }
    elif data.get("dataProductItem") is not None:
        import capo_datazone.types.data_product_result_item

        return {
            "dataProductItem": capo_datazone.types.data_product_result_item._deserialize_json(
                data["dataProductItem"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "SearchInventoryResultItem: no recognized variant key"
        )


def _redact_sensitive(value: SearchInventoryResultItem) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "glossaryItem" in value:
        import capo_datazone.types.glossary_item

        out["glossaryItem"] = capo_datazone.types.glossary_item._redact_sensitive(
            value["glossaryItem"]
        )
    if "glossaryTermItem" in value:
        import capo_datazone.types.glossary_term_item

        out["glossaryTermItem"] = (
            capo_datazone.types.glossary_term_item._redact_sensitive(
                value["glossaryTermItem"]
            )
        )
    if "assetItem" in value:
        import capo_datazone.types.asset_item

        out["assetItem"] = capo_datazone.types.asset_item._redact_sensitive(
            value["assetItem"]
        )
    if "dataProductItem" in value:
        import capo_datazone.types.data_product_result_item

        out["dataProductItem"] = (
            capo_datazone.types.data_product_result_item._redact_sensitive(
                value["dataProductItem"]
            )
        )
    return out
