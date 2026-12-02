"""Generated from Smithy shape ``com.amazonaws.iam#DisableWorkloadIdentityProviderOutboundSignerResponse``."""

from typing_extensions import TypedDict

from capo_iam._protocol.xml import Element


class DisableWorkloadIdentityProviderOutboundSignerResponse(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def serialize_query(
    value: DisableWorkloadIdentityProviderOutboundSignerResponse,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pass


def deserialize_query(
    el: Element,
) -> DisableWorkloadIdentityProviderOutboundSignerResponse:
    out: DisableWorkloadIdentityProviderOutboundSignerResponse = {}  # type: ignore[typeddict-item]
    return out
