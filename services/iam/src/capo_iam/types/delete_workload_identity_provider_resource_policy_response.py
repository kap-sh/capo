"""Generated from Smithy shape ``com.amazonaws.iam#DeleteWorkloadIdentityProviderResourcePolicyResponse``."""

from typing_extensions import TypedDict

from capo_iam._protocol.xml import Element


class DeleteWorkloadIdentityProviderResourcePolicyResponse(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def serialize_query(
    value: DeleteWorkloadIdentityProviderResourcePolicyResponse,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pass


def deserialize_query(
    el: Element,
) -> DeleteWorkloadIdentityProviderResourcePolicyResponse:
    out: DeleteWorkloadIdentityProviderResourcePolicyResponse = {}  # type: ignore[typeddict-item]
    return out
