"""Generated from Smithy shape ``com.amazonaws.codepipeline#UntagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codepipeline.types.resource_arn
    import capo_codepipeline.types.tag_key_list


class UntagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_codepipeline.types.resource_arn.ResourceArn"
    """<p> The Amazon Resource Name (ARN) of the resource to remove tags from.</p>"""
    tag_keys: "capo_codepipeline.types.tag_key_list.TagKeyList"
    """<p>The list of keys for the tags to be removed from the resource.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UntagResourceInput) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    import capo_codepipeline.types.tag_key_list

    out["tagKeys"] = capo_codepipeline.types.tag_key_list._serialize_aws_json_1_1(
        value["tag_keys"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UntagResourceInput) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    import capo_codepipeline.types.tag_key_list

    out["tagKeys"] = capo_codepipeline.types.tag_key_list._serialize_cbor(
        value["tag_keys"]
    )
    return out
