"""Generated from Smithy shape ``com.amazonaws.medialive#CreateTagsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string
    import capo_medialive.types.tags


class CreateTagsRequest(TypedDict, closed=True):
    resource_arn: "capo_medialive.types.__string.__string"
    tags: NotRequired["capo_medialive.types.tags.Tags"]


# --- restJson1 ser/de ---
def _serialize_json(value: CreateTagsRequest) -> dict:
    out: dict = {}
    if "tags" in value:
        import capo_medialive.types.tags

        out["tags"] = capo_medialive.types.tags._serialize_json(value["tags"])
    return out
