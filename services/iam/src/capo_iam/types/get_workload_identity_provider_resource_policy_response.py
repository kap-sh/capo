"""Generated from Smithy shape ``com.amazonaws.iam#GetWorkloadIdentityProviderResourcePolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.arn_type
    import capo_iam.types.policy_document_type


class GetWorkloadIdentityProviderResourcePolicyResponse(TypedDict, closed=True):
    arn: "capo_iam.types.arn_type.arnType"
    """<p>The provider's Amazon Resource Name (ARN). Note that this element is named <code>Arn</code>, not <code>WorkloadIdentityProviderArn</code> as on the request.</p>"""
    policy_document: "capo_iam.types.policy_document_type.policyDocumentType"
    """<p>The resource policy attached to the provider, returned exactly as stored.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: GetWorkloadIdentityProviderResourcePolicyResponse,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}Arn", str(value["arn"])))
    pairs.append((f"{key_prefix}PolicyDocument", str(value["policy_document"])))


def deserialize_query(el: Element) -> GetWorkloadIdentityProviderResourcePolicyResponse:
    out: GetWorkloadIdentityProviderResourcePolicyResponse = {}  # type: ignore[typeddict-item]
    child_arn = el.find("Arn")
    if child_arn is not None:
        out["arn"] = str(child_arn.text or "")
    else:
        out["arn"] = ""
    child_policy_document = el.find("PolicyDocument")
    if child_policy_document is not None:
        out["policy_document"] = str(child_policy_document.text or "")
    else:
        out["policy_document"] = ""
    return out
