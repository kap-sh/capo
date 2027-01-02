"""Generated from Smithy shape ``com.amazonaws.omics#ListAnnotationStoreVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.annotation_store_version_items


class ListAnnotationStoreVersionsResponse(TypedDict, closed=True):
    annotation_store_versions: NotRequired[
        "capo_omics.types.annotation_store_version_items.AnnotationStoreVersionItems"
    ]
    """<p> Lists all versions of an annotation store. </p>"""
    next_token: NotRequired["str"]
    """<p> Specifies the pagination token from a previous request to retrieve the next page of results. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAnnotationStoreVersionsResponse:
    out: ListAnnotationStoreVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("annotationStoreVersions") is not None:
        import capo_omics.types.annotation_store_version_items

        out["annotation_store_versions"] = (
            capo_omics.types.annotation_store_version_items._deserialize_json(
                data["annotationStoreVersions"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
