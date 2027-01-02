"""Generated from Smithy shape ``com.amazonaws.networkmanager#RegisterTransitGatewayResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.transit_gateway_registration


class RegisterTransitGatewayResponse(TypedDict, closed=True):
    transit_gateway_registration: NotRequired[
        "capo_networkmanager.types.transit_gateway_registration.TransitGatewayRegistration"
    ]
    """<p>Information about the transit gateway registration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RegisterTransitGatewayResponse:
    out: RegisterTransitGatewayResponse = {}  # type: ignore[typeddict-item]
    if data.get("TransitGatewayRegistration") is not None:
        import capo_networkmanager.types.transit_gateway_registration

        out["transit_gateway_registration"] = (
            capo_networkmanager.types.transit_gateway_registration._deserialize_json(
                data["TransitGatewayRegistration"]
            )
        )
    return out
