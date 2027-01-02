"""Generated from Smithy shape ``com.amazonaws.iam#UpdateWorkloadIdentityProviderOutboundSignerResponse``."""

from typing_extensions import TypedDict

from capo_iam._protocol.xml import Element


class UpdateWorkloadIdentityProviderOutboundSignerResponse(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(
    el: Element,
) -> UpdateWorkloadIdentityProviderOutboundSignerResponse:
    out: UpdateWorkloadIdentityProviderOutboundSignerResponse = {}  # type: ignore[typeddict-item]
    return out
