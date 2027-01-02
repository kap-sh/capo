"""Generated from Smithy shape ``com.amazonaws.networkmanager#TransitGatewayRegistrationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.transit_gateway_registration

TransitGatewayRegistrationList: TypeAlias = list[
    "capo_networkmanager.types.transit_gateway_registration.TransitGatewayRegistration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TransitGatewayRegistrationList:
    import capo_networkmanager.types.transit_gateway_registration

    out: TransitGatewayRegistrationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_networkmanager.types.transit_gateway_registration._deserialize_json(
                item
            )
        )
    return out
