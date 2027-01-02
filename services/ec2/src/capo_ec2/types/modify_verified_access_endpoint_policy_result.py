"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyVerifiedAccessEndpointPolicyResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.string
    import capo_ec2.types.verified_access_sse_specification_response


class ModifyVerifiedAccessEndpointPolicyResult(TypedDict, closed=True):
    policy_enabled: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>The status of the Verified Access policy.</p>"""
    policy_document: NotRequired["capo_ec2.types.string.String"]
    """<p>The Verified Access policy document.</p>"""
    sse_specification: NotRequired[
        "capo_ec2.types.verified_access_sse_specification_response.VerifiedAccessSseSpecificationResponse"
    ]
    """<p>The options in use for server side encryption.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ModifyVerifiedAccessEndpointPolicyResult:
    out: ModifyVerifiedAccessEndpointPolicyResult = {}  # type: ignore[typeddict-item]
    child_policy_enabled = el.find("policyEnabled")
    if child_policy_enabled is not None:
        out["policy_enabled"] = (child_policy_enabled.text or "").lower() == "true"
    child_policy_document = el.find("policyDocument")
    if child_policy_document is not None:
        out["policy_document"] = str(child_policy_document.text or "")
    child_sse_specification = el.find("sseSpecification")
    if child_sse_specification is not None:
        import capo_ec2.types.verified_access_sse_specification_response

        out["sse_specification"] = (
            capo_ec2.types.verified_access_sse_specification_response._deserialize_ec2_query(
                child_sse_specification
            )
        )
    return out
