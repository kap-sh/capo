"""Generated from Smithy shape ``com.amazonaws.rds#DeregisterDBProxyTargetsResponse``."""

from typing_extensions import TypedDict

from capo_rds._protocol.xml import Element


class DeregisterDBProxyTargetsResponse(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DeregisterDBProxyTargetsResponse:
    out: DeregisterDBProxyTargetsResponse = {}  # type: ignore[typeddict-item]
    return out
