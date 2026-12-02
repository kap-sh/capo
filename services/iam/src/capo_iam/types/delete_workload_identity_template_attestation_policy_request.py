"""Generated from Smithy shape ``com.amazonaws.iam#DeleteWorkloadIdentityTemplateAttestationPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.arn_type


class DeleteWorkloadIdentityTemplateAttestationPolicyRequest(TypedDict, closed=True):
    workload_identity_template_arn: "capo_iam.types.arn_type.arnType"
    """<p>The Amazon Resource Name (ARN) of the template whose policy is removed.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: DeleteWorkloadIdentityTemplateAttestationPolicyRequest,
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


def deserialize_query(
    el: Element,
) -> DeleteWorkloadIdentityTemplateAttestationPolicyRequest:
    out: DeleteWorkloadIdentityTemplateAttestationPolicyRequest = {}  # type: ignore[typeddict-item]
    child_workload_identity_template_arn = el.find("WorkloadIdentityTemplateArn")
    if child_workload_identity_template_arn is not None:
        out["workload_identity_template_arn"] = str(
            child_workload_identity_template_arn.text or ""
        )
    else:
        out["workload_identity_template_arn"] = ""
    return out
