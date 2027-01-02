"""Generated from Smithy shape ``com.amazonaws.storagegateway#RemoveTagsFromResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.resource_arn
    import capo_storage_gateway.types.tag_keys


class RemoveTagsFromResourceInput(TypedDict, closed=True):
    resource_arn: "capo_storage_gateway.types.resource_arn.ResourceARN"
    """<p>The Amazon Resource Name (ARN) of the resource you want to remove the tags from.</p>"""
    tag_keys: "capo_storage_gateway.types.tag_keys.TagKeys"
    """<p>The keys of the tags you want to remove from the specified resource. A tag is composed of a key-value pair.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RemoveTagsFromResourceInput) -> dict:
    out: dict = {}
    out["ResourceARN"] = value["resource_arn"]
    import capo_storage_gateway.types.tag_keys

    out["TagKeys"] = capo_storage_gateway.types.tag_keys._serialize_aws_json_1_1(
        value["tag_keys"]
    )
    return out
