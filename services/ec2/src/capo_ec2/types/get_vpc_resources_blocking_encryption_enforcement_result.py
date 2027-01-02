"""Generated from Smithy shape ``com.amazonaws.ec2#GetVpcResourcesBlockingEncryptionEnforcementResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.vpc_encryption_non_compliant_resource_list


class GetVpcResourcesBlockingEncryptionEnforcementResult(TypedDict, closed=True):
    non_compliant_resources: NotRequired[
        "capo_ec2.types.vpc_encryption_non_compliant_resource_list.VpcEncryptionNonCompliantResourceList"
    ]
    """<p>Information about resources that are blocking encryption enforcement.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to include in another request to get the next page of items. This value is <code>null</code> when there are no more items to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> GetVpcResourcesBlockingEncryptionEnforcementResult:
    out: GetVpcResourcesBlockingEncryptionEnforcementResult = {}  # type: ignore[typeddict-item]
    child_non_compliant_resources = el.find("nonCompliantResourceSet")
    if child_non_compliant_resources is not None:
        import capo_ec2.types.vpc_encryption_non_compliant_resource_list

        out["non_compliant_resources"] = (
            capo_ec2.types.vpc_encryption_non_compliant_resource_list._deserialize_ec2_query(
                child_non_compliant_resources
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
