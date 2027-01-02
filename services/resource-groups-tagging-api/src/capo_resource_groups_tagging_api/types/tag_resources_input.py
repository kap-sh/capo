"""Generated from Smithy shape ``com.amazonaws.resourcegroupstaggingapi#TagResourcesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_resource_groups_tagging_api.types.resource_arn_list_for_tag_untag
    import capo_resource_groups_tagging_api.types.tag_map


class TagResourcesInput(TypedDict, closed=True):
    resource_arn_list: "capo_resource_groups_tagging_api.types.resource_arn_list_for_tag_untag.ResourceARNListForTagUntag"
    """<p>Specifies the list of ARNs of the resources that you want to apply tags to.</p> <p>An ARN (Amazon Resource Name) uniquely identifies a resource. For more information, see <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html">Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces</a> in the <i>Amazon Web Services General Reference</i>.</p>"""
    tags: "capo_resource_groups_tagging_api.types.tag_map.TagMap"
    """<p>Specifies a list of tags that you want to add to the specified resources. A tag consists of a key and a value that you define.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagResourcesInput) -> dict:
    out: dict = {}
    import capo_resource_groups_tagging_api.types.resource_arn_list_for_tag_untag

    out["ResourceARNList"] = (
        capo_resource_groups_tagging_api.types.resource_arn_list_for_tag_untag._serialize_aws_json_1_1(
            value["resource_arn_list"]
        )
    )
    import capo_resource_groups_tagging_api.types.tag_map

    out["Tags"] = (
        capo_resource_groups_tagging_api.types.tag_map._serialize_aws_json_1_1(
            value["tags"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TagResourcesInput) -> dict:
    out: dict = {}
    import capo_resource_groups_tagging_api.types.resource_arn_list_for_tag_untag

    out["ResourceARNList"] = (
        capo_resource_groups_tagging_api.types.resource_arn_list_for_tag_untag._serialize_cbor(
            value["resource_arn_list"]
        )
    )
    import capo_resource_groups_tagging_api.types.tag_map

    out["Tags"] = capo_resource_groups_tagging_api.types.tag_map._serialize_cbor(
        value["tags"]
    )
    return out
