"""Generated from Smithy shape ``com.amazonaws.iam#DeleteWorkloadIdentityTemplateAttestationPolicyResponse``."""

from typing_extensions import TypedDict

from capo_iam._protocol.xml import Element


class DeleteWorkloadIdentityTemplateAttestationPolicyResponse(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def serialize_query(
    value: DeleteWorkloadIdentityTemplateAttestationPolicyResponse,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pass


def deserialize_query(
    el: Element,
) -> DeleteWorkloadIdentityTemplateAttestationPolicyResponse:
    out: DeleteWorkloadIdentityTemplateAttestationPolicyResponse = {}  # type: ignore[typeddict-item]
    return out
