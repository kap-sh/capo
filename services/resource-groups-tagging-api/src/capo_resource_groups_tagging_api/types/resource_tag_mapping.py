"""Generated from Smithy shape ``com.amazonaws.resourcegroupstaggingapi#ResourceTagMapping``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resource_groups_tagging_api.types.compliance_details
    import capo_resource_groups_tagging_api.types.resource_arn
    import capo_resource_groups_tagging_api.types.tag_list


class ResourceTagMapping(TypedDict, closed=True):
    resource_arn: NotRequired[
        "capo_resource_groups_tagging_api.types.resource_arn.ResourceARN"
    ]
    """<p>The ARN of the resource.</p>"""
    tags: NotRequired["capo_resource_groups_tagging_api.types.tag_list.TagList"]
    """<p>The tags that have been applied to one or more Amazon Web Services resources.</p>"""
    compliance_details: NotRequired[
        "capo_resource_groups_tagging_api.types.compliance_details.ComplianceDetails"
    ]
    """<p>Information that shows whether a resource is compliant with the effective tag policy, including details on any noncompliant tag keys.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ResourceTagMapping:
    out: ResourceTagMapping = {}  # type: ignore[typeddict-item]
    if data.get("ResourceARN") is not None:
        out["resource_arn"] = data["ResourceARN"]
    if data.get("Tags") is not None:
        import capo_resource_groups_tagging_api.types.tag_list

        out["tags"] = (
            capo_resource_groups_tagging_api.types.tag_list._deserialize_aws_json_1_1(
                data["Tags"]
            )
        )
    if data.get("ComplianceDetails") is not None:
        import capo_resource_groups_tagging_api.types.compliance_details

        out["compliance_details"] = (
            capo_resource_groups_tagging_api.types.compliance_details._deserialize_aws_json_1_1(
                data["ComplianceDetails"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ResourceTagMapping:
    out: ResourceTagMapping = {}  # type: ignore[typeddict-item]
    if data.get("ResourceARN") is not None:
        out["resource_arn"] = data["ResourceARN"]
    if data.get("Tags") is not None:
        import capo_resource_groups_tagging_api.types.tag_list

        out["tags"] = capo_resource_groups_tagging_api.types.tag_list._deserialize_cbor(
            data["Tags"]
        )
    if data.get("ComplianceDetails") is not None:
        import capo_resource_groups_tagging_api.types.compliance_details

        out["compliance_details"] = (
            capo_resource_groups_tagging_api.types.compliance_details._deserialize_cbor(
                data["ComplianceDetails"]
            )
        )
    return out
