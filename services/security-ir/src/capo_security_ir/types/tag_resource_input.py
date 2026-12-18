"""Generated from Smithy shape ``com.amazonaws.securityir#TagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_security_ir.types.arn
    import capo_security_ir.types.tag_map


class TagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_security_ir.types.arn.Arn"
    """<p>Required element for TagResource to identify the ARN for the resource to add a tag to.</p>"""
    tags: "capo_security_ir.types.tag_map.TagMap"
    """<p>Required element for ListTagsForResource to provide the content for a tag.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: TagResourceInput) -> dict:
    out: dict = {}
    import capo_security_ir.types.tag_map

    out["tags"] = capo_security_ir.types.tag_map.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> TagResourceInput:
    out: TagResourceInput = {}  # type: ignore[typeddict-item]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    else:
        out["resource_arn"] = ""
    if data.get("tags") is not None:
        import capo_security_ir.types.tag_map

        out["tags"] = capo_security_ir.types.tag_map.deserialize_json(data["tags"])
    else:
        out["tags"] = {}
    return out
