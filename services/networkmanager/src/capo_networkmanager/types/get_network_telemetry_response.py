"""Generated from Smithy shape ``com.amazonaws.networkmanager#GetNetworkTelemetryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.network_telemetry_list
    import capo_networkmanager.types.next_token


class GetNetworkTelemetryResponse(TypedDict, closed=True):
    network_telemetry: NotRequired[
        "capo_networkmanager.types.network_telemetry_list.NetworkTelemetryList"
    ]
    """<p>The network telemetry.</p>"""
    next_token: NotRequired["capo_networkmanager.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetNetworkTelemetryResponse:
    out: GetNetworkTelemetryResponse = {}  # type: ignore[typeddict-item]
    if data.get("NetworkTelemetry") is not None:
        import capo_networkmanager.types.network_telemetry_list

        out["network_telemetry"] = (
            capo_networkmanager.types.network_telemetry_list._deserialize_json(
                data["NetworkTelemetry"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
