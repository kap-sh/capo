"""Generated from Smithy shape ``com.amazonaws.pinpoint#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.tags_model


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags_model: NotRequired["capo_pinpoint.types.tags_model.TagsModel"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("TagsModel") is not None:
        import capo_pinpoint.types.tags_model

        out["tags_model"] = capo_pinpoint.types.tags_model._deserialize_json(
            data["TagsModel"]
        )
    return out
