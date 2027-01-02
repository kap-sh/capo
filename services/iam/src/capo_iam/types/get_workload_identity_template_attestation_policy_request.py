"""Generated from Smithy shape ``com.amazonaws.iam#GetWorkloadIdentityTemplateAttestationPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iam.types.arn_type


class GetWorkloadIdentityTemplateAttestationPolicyRequest(TypedDict, closed=True):
    workload_identity_template_arn: "capo_iam.types.arn_type.arnType"
    """<p>The Amazon Resource Name (ARN) of the template whose policy is retrieved.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: GetWorkloadIdentityTemplateAttestationPolicyRequest,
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
