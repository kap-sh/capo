"""Generated from Smithy shape ``com.amazonaws.resourcegroupstaggingapi#UntagResourcesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_resource_groups_tagging_api.types.resource_arn_list_for_tag_untag
    import capo_resource_groups_tagging_api.types.tag_key_list_for_untag


class UntagResourcesInput(TypedDict, closed=True):
    resource_arn_list: "capo_resource_groups_tagging_api.types.resource_arn_list_for_tag_untag.ResourceARNListForTagUntag"
    """<p>Specifies a list of ARNs of the resources that you want to remove tags from.</p> <p>An ARN (Amazon Resource Name) uniquely identifies a resource. For more information, see <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html">Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces</a> in the <i>Amazon Web Services General Reference</i>.</p>"""
    tag_keys: "capo_resource_groups_tagging_api.types.tag_key_list_for_untag.TagKeyListForUntag"
    """<p>Specifies a list of tag keys that you want to remove from the specified resources.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UntagResourcesInput) -> dict:
    out: dict = {}
    import capo_resource_groups_tagging_api.types.resource_arn_list_for_tag_untag

    out["ResourceARNList"] = (
        capo_resource_groups_tagging_api.types.resource_arn_list_for_tag_untag._serialize_aws_json_1_1(
            value["resource_arn_list"]
        )
    )
    import capo_resource_groups_tagging_api.types.tag_key_list_for_untag

    out["TagKeys"] = (
        capo_resource_groups_tagging_api.types.tag_key_list_for_untag._serialize_aws_json_1_1(
            value["tag_keys"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UntagResourcesInput) -> dict:
    out: dict = {}
    import capo_resource_groups_tagging_api.types.resource_arn_list_for_tag_untag

    out["ResourceARNList"] = (
        capo_resource_groups_tagging_api.types.resource_arn_list_for_tag_untag._serialize_cbor(
            value["resource_arn_list"]
        )
    )
    import capo_resource_groups_tagging_api.types.tag_key_list_for_untag

    out["TagKeys"] = (
        capo_resource_groups_tagging_api.types.tag_key_list_for_untag._serialize_cbor(
            value["tag_keys"]
        )
    )
    return out
