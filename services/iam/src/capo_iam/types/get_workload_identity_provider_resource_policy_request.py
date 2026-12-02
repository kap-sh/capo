"""Generated from Smithy shape ``com.amazonaws.iam#GetWorkloadIdentityProviderResourcePolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.arn_type


class GetWorkloadIdentityProviderResourcePolicyRequest(TypedDict, closed=True):
    workload_identity_provider_arn: "capo_iam.types.arn_type.arnType"
    """<p>The Amazon Resource Name (ARN) of the provider whose resource policy you want to read.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: GetWorkloadIdentityProviderResourcePolicyRequest,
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


def deserialize_query(el: Element) -> GetWorkloadIdentityProviderResourcePolicyRequest:
    out: GetWorkloadIdentityProviderResourcePolicyRequest = {}  # type: ignore[typeddict-item]
    child_workload_identity_provider_arn = el.find("WorkloadIdentityProviderArn")
    if child_workload_identity_provider_arn is not None:
        out["workload_identity_provider_arn"] = str(
            child_workload_identity_provider_arn.text or ""
        )
    else:
        out["workload_identity_provider_arn"] = ""
    return out
