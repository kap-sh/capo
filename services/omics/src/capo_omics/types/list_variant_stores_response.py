"""Generated from Smithy shape ``com.amazonaws.omics#ListVariantStoresResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.variant_store_items


class ListVariantStoresResponse(TypedDict, closed=True):
    variant_stores: NotRequired[
        "capo_omics.types.variant_store_items.VariantStoreItems"
    ]
    """<p>A list of variant stores.</p>"""
    next_token: NotRequired["str"]
    """<p>A pagination token that's included if more results are available.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListVariantStoresResponse:
    out: ListVariantStoresResponse = {}  # type: ignore[typeddict-item]
    if data.get("variantStores") is not None:
        import capo_omics.types.variant_store_items

        out["variant_stores"] = capo_omics.types.variant_store_items._deserialize_json(
            data["variantStores"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
