"""Generated from Smithy shape ``com.amazonaws.iam#PutWorkloadIdentityProviderResourcePolicyResponse``."""

from typing_extensions import TypedDict

from capo_iam._protocol.xml import Element


class PutWorkloadIdentityProviderResourcePolicyResponse(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def serialize_query(
    value: PutWorkloadIdentityProviderResourcePolicyResponse,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pass


def deserialize_query(el: Element) -> PutWorkloadIdentityProviderResourcePolicyResponse:
    out: PutWorkloadIdentityProviderResourcePolicyResponse = {}  # type: ignore[typeddict-item]
    return out
