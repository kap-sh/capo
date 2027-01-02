"""Generated from Smithy shape ``com.amazonaws.guardduty#NetworkEndpoints``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.network_endpoint

NetworkEndpoints: TypeAlias = list[
    "capo_guardduty.types.network_endpoint.NetworkEndpoint"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NetworkEndpoints:
    import capo_guardduty.types.network_endpoint

    out: NetworkEndpoints = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.network_endpoint._deserialize_json(item))
    return out
