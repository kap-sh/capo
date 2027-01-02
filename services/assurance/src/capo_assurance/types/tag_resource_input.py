"""Generated from Smithy shape ``com.amazonaws.assurance#TagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.resource_arn
    import capo_assurance.types.tag_list


class TagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_assurance.types.resource_arn.ResourceArn"
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""
    tags: "capo_assurance.types.tag_list.TagList"
    """<p>The tags attached to the resource, as key-value pairs.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TagResourceInput) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    import capo_assurance.types.tag_list

    out["tags"] = capo_assurance.types.tag_list._serialize_cbor(value["tags"])
    return out
