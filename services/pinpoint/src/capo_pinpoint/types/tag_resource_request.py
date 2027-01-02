"""Generated from Smithy shape ``com.amazonaws.pinpoint#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.tags_model


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_pinpoint.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""
    tags_model: NotRequired["capo_pinpoint.types.tags_model.TagsModel"]


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    if "tags_model" in value:
        import capo_pinpoint.types.tags_model

        out["TagsModel"] = capo_pinpoint.types.tags_model._serialize_json(
            value["tags_model"]
        )
    return out
