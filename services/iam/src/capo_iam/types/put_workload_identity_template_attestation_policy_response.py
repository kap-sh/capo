"""Generated from Smithy shape ``com.amazonaws.iam#PutWorkloadIdentityTemplateAttestationPolicyResponse``."""

from typing_extensions import TypedDict

from capo_iam._protocol.xml import Element


class PutWorkloadIdentityTemplateAttestationPolicyResponse(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def serialize_query(
    value: PutWorkloadIdentityTemplateAttestationPolicyResponse,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pass


def deserialize_query(
    el: Element,
) -> PutWorkloadIdentityTemplateAttestationPolicyResponse:
    out: PutWorkloadIdentityTemplateAttestationPolicyResponse = {}  # type: ignore[typeddict-item]
    return out
