"""Generated from Smithy shape ``com.amazonaws.cloudextensions#TagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.arn
    import capo_cloudextensions.types.tag_map


class TagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_cloudextensions.types.arn.Arn"
    """The ARN of the profile or profile entry to tag."""
    tags: "capo_cloudextensions.types.tag_map.TagMap"
    """The tags to add or replace."""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceInput) -> dict:
    out: dict = {}
    import capo_cloudextensions.types.tag_map

    out["tags"] = capo_cloudextensions.types.tag_map._serialize_json(value["tags"])
    return out
