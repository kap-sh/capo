"""Generated from Smithy shape ``com.amazonaws.iam#PutWorkloadIdentityProviderResourcePolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iam.types.arn_type
    import capo_iam.types.policy_document_type


class PutWorkloadIdentityProviderResourcePolicyRequest(TypedDict, closed=True):
    workload_identity_provider_arn: "capo_iam.types.arn_type.arnType"
    """<p>The Amazon Resource Name (ARN) of the provider to attach the policy to.</p>"""
    policy_document: "capo_iam.types.policy_document_type.policyDocumentType"
    """<p>The resource policy to attach, written whole.</p> <p>Application-level quotas can bind sooner than the length constraint shown here, in which case the request returns <code>LimitExceededException</code>.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: PutWorkloadIdentityProviderResourcePolicyRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append(
        (
            f"{key_prefix}WorkloadIdentityProviderArn",
            str(value["workload_identity_provider_arn"]),
        )
    )
    pairs.append((f"{key_prefix}PolicyDocument", str(value["policy_document"])))
