"""Generated from Smithy shape ``com.amazonaws.medialive#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string


class ListTagsForResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_medialive.types.__string.__string"


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    return out
