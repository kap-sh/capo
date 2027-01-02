"""Generated from Smithy shape ``com.amazonaws.networkmanager#TransitGatewayRegistrationStateReason``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.constrained_string
    import capo_networkmanager.types.transit_gateway_registration_state


class TransitGatewayRegistrationStateReason(TypedDict, closed=True):
    code: NotRequired[
        "capo_networkmanager.types.transit_gateway_registration_state.TransitGatewayRegistrationState"
    ]
    """<p>The code for the state reason.</p>"""
    message: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>The message for the state reason.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TransitGatewayRegistrationStateReason:
    out: TransitGatewayRegistrationStateReason = {}  # type: ignore[typeddict-item]
    if data.get("Code") is not None:
        import capo_networkmanager.types.transit_gateway_registration_state

        out["code"] = (
            capo_networkmanager.types.transit_gateway_registration_state._deserialize_json(
                data["Code"]
            )
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
