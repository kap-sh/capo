"""Generated from Smithy shape ``com.amazonaws.ec2#GetIpamPolicyAllocationRulesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam_policy_document_set
    import capo_ec2.types.next_token


class GetIpamPolicyAllocationRulesResult(TypedDict, closed=True):
    ipam_policy_documents: NotRequired[
        "capo_ec2.types.ipam_policy_document_set.IpamPolicyDocumentSet"
    ]
    """<p>The IPAM policy documents containing the allocation rules.</p> <p>Allocation rules are optional configurations within an IPAM policy that map Amazon Web Services resource types to specific IPAM pools. If no rules are defined, the resource types default to using Amazon-provided IP addresses.</p>"""
    next_token: NotRequired["capo_ec2.types.next_token.NextToken"]
    """<p>The token to use to retrieve the next page of results.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> GetIpamPolicyAllocationRulesResult:
    out: GetIpamPolicyAllocationRulesResult = {}  # type: ignore[typeddict-item]
    child_ipam_policy_documents = el.find("ipamPolicyDocumentSet")
    if child_ipam_policy_documents is not None:
        import capo_ec2.types.ipam_policy_document_set

        out["ipam_policy_documents"] = (
            capo_ec2.types.ipam_policy_document_set._deserialize_ec2_query(
                child_ipam_policy_documents
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
