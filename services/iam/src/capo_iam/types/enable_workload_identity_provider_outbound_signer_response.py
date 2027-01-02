"""Generated from Smithy shape ``com.amazonaws.iam#EnableWorkloadIdentityProviderOutboundSignerResponse``."""

from typing_extensions import TypedDict

from capo_iam._protocol.xml import Element


class EnableWorkloadIdentityProviderOutboundSignerResponse(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(
    el: Element,
) -> EnableWorkloadIdentityProviderOutboundSignerResponse:
    out: EnableWorkloadIdentityProviderOutboundSignerResponse = {}  # type: ignore[typeddict-item]
    return out
