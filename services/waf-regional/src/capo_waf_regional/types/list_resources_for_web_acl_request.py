"""Generated from Smithy shape ``com.amazonaws.wafregional#ListResourcesForWebACLRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.resource_id
    import capo_waf_regional.types.resource_type


class ListResourcesForWebACLRequest(TypedDict, closed=True):
    web_acl_id: "capo_waf_regional.types.resource_id.ResourceId"
    """<p>The unique identifier (ID) of the web ACL for which to list the associated resources.</p>"""
    resource_type: NotRequired["capo_waf_regional.types.resource_type.ResourceType"]
    """<p>The type of resource to list, either an application load balancer or Amazon API Gateway.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListResourcesForWebACLRequest) -> dict:
    out: dict = {}
    out["WebACLId"] = value["web_acl_id"]
    if "resource_type" in value:
        import capo_waf_regional.types.resource_type

        out["ResourceType"] = (
            capo_waf_regional.types.resource_type._serialize_aws_json_1_1(
                value["resource_type"]
            )
        )
    return out
