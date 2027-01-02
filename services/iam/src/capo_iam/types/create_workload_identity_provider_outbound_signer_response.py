"""Generated from Smithy shape ``com.amazonaws.iam#CreateWorkloadIdentityProviderOutboundSignerResponse``."""

from typing_extensions import TypedDict

from capo_iam._protocol.xml import Element


class CreateWorkloadIdentityProviderOutboundSignerResponse(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(
    el: Element,
) -> CreateWorkloadIdentityProviderOutboundSignerResponse:
    out: CreateWorkloadIdentityProviderOutboundSignerResponse = {}  # type: ignore[typeddict-item]
    return out
