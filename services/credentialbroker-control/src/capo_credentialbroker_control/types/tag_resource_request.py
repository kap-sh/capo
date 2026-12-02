"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.resource_arn
    import capo_credentialbroker_control.types.tag_map


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_credentialbroker_control.types.resource_arn.ResourceArn"
    """<p>Amazon Resource Name of a taggable resource, either a credential provider pool or a credential provider within a pool.</p>"""
    tags: "capo_credentialbroker_control.types.tag_map.TagMap"
    """<p>Tags attached to a resource, as key-value pairs. Keys are unique within a resource and are case-sensitive. Use tags to categorize resources and to control access with tag-based IAM policies.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    import capo_credentialbroker_control.types.tag_map

    out["tags"] = capo_credentialbroker_control.types.tag_map.serialize_json(
        value["tags"]
    )
    return out


def deserialize_json(data: dict) -> TagResourceRequest:
    out: TagResourceRequest = {}  # type: ignore[typeddict-item]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    else:
        out["resource_arn"] = ""
    if data.get("tags") is not None:
        import capo_credentialbroker_control.types.tag_map

        out["tags"] = capo_credentialbroker_control.types.tag_map.deserialize_json(
            data["tags"]
        )
    else:
        out["tags"] = {}
    return out
