"""Generated from Smithy shape ``com.amazonaws.omics#ListAnnotationStoresResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.annotation_store_items


class ListAnnotationStoresResponse(TypedDict, closed=True):
    annotation_stores: NotRequired[
        "capo_omics.types.annotation_store_items.AnnotationStoreItems"
    ]
    """<p>A list of stores.</p>"""
    next_token: NotRequired["str"]
    """<p>A pagination token that's included if more results are available.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAnnotationStoresResponse:
    out: ListAnnotationStoresResponse = {}  # type: ignore[typeddict-item]
    if data.get("annotationStores") is not None:
        import capo_omics.types.annotation_store_items

        out["annotation_stores"] = (
            capo_omics.types.annotation_store_items._deserialize_json(
                data["annotationStores"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
