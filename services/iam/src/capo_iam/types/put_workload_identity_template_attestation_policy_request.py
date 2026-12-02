"""Generated from Smithy shape ``com.amazonaws.iam#PutWorkloadIdentityTemplateAttestationPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.arn_type
    import capo_iam.types.policy_document_type


class PutWorkloadIdentityTemplateAttestationPolicyRequest(TypedDict, closed=True):
    workload_identity_template_arn: "capo_iam.types.arn_type.arnType"
    """<p>The Amazon Resource Name (ARN) of the template whose policy is set.</p>"""
    attestation_policy: "capo_iam.types.policy_document_type.policyDocumentType"
    """<p>The attestation policy to set on the template.</p> <p>The policy's conditions must fit the template's stored <code>PathPattern</code>. A policy that does not returns <code>InvalidInputException</code>.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: PutWorkloadIdentityTemplateAttestationPolicyRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append(
        (
            f"{key_prefix}WorkloadIdentityTemplateArn",
            str(value["workload_identity_template_arn"]),
        )
    )
    pairs.append((f"{key_prefix}AttestationPolicy", str(value["attestation_policy"])))


def deserialize_query(
    el: Element,
) -> PutWorkloadIdentityTemplateAttestationPolicyRequest:
    out: PutWorkloadIdentityTemplateAttestationPolicyRequest = {}  # type: ignore[typeddict-item]
    child_workload_identity_template_arn = el.find("WorkloadIdentityTemplateArn")
    if child_workload_identity_template_arn is not None:
        out["workload_identity_template_arn"] = str(
            child_workload_identity_template_arn.text or ""
        )
    else:
        out["workload_identity_template_arn"] = ""
    child_attestation_policy = el.find("AttestationPolicy")
    if child_attestation_policy is not None:
        out["attestation_policy"] = str(child_attestation_policy.text or "")
    else:
        out["attestation_policy"] = ""
    return out
