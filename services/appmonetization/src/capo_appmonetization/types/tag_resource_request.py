"""Generated from Smithy shape ``com.amazonaws.appmonetization#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.tag_map
    import capo_appmonetization.types.taggable_resource_arn


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_appmonetization.types.taggable_resource_arn.TaggableResourceArn"
    """ARN of the app, pricing plan, billing metric or one-time price to tag."""
    tags: "capo_appmonetization.types.tag_map.TagMap"
    """Tags to add. A tag whose key already exists on the resource has its value overwritten."""


# --- restJson1 ser/de ---
def serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    import capo_appmonetization.types.tag_map

    out["tags"] = capo_appmonetization.types.tag_map.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> TagResourceRequest:
    out: TagResourceRequest = {}  # type: ignore[typeddict-item]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    else:
        out["resource_arn"] = ""
    if data.get("tags") is not None:
        import capo_appmonetization.types.tag_map

        out["tags"] = capo_appmonetization.types.tag_map.deserialize_json(data["tags"])
    else:
        out["tags"] = {}
    return out
