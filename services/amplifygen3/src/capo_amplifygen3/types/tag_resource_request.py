"""Generated from Smithy shape ``com.amazonaws.amplifygen3#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.resource_arn
    import capo_amplifygen3.types.tag_map


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_amplifygen3.types.resource_arn.ResourceArn"
    """<p>The Amazon Resource Name (ARN) of the resource to tag.</p>"""
    tags: "capo_amplifygen3.types.tag_map.TagMap"
    """<p>The tags to add to the resource.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.tag_map

    out["Tags"] = capo_amplifygen3.types.tag_map.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> TagResourceRequest:
    out: TagResourceRequest = {}  # type: ignore[typeddict-item]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    else:
        out["resource_arn"] = ""
    if data.get("Tags") is not None:
        import capo_amplifygen3.types.tag_map

        out["tags"] = capo_amplifygen3.types.tag_map.deserialize_json(data["Tags"])
    else:
        out["tags"] = {}
    return out
