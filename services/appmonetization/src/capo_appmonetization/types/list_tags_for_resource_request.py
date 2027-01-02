"""Generated from Smithy shape ``com.amazonaws.appmonetization#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.taggable_resource_arn


class ListTagsForResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_appmonetization.types.taggable_resource_arn.TaggableResourceArn"
    """ARN of the app, pricing plan, billing metric or one-time price whose tags to list."""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    return out
