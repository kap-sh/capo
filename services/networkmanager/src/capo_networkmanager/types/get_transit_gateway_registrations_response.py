"""Generated from Smithy shape ``com.amazonaws.networkmanager#GetTransitGatewayRegistrationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.next_token
    import capo_networkmanager.types.transit_gateway_registration_list


class GetTransitGatewayRegistrationsResponse(TypedDict, closed=True):
    transit_gateway_registrations: NotRequired[
        "capo_networkmanager.types.transit_gateway_registration_list.TransitGatewayRegistrationList"
    ]
    """<p>The transit gateway registrations.</p>"""
    next_token: NotRequired["capo_networkmanager.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTransitGatewayRegistrationsResponse:
    out: GetTransitGatewayRegistrationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("TransitGatewayRegistrations") is not None:
        import capo_networkmanager.types.transit_gateway_registration_list

        out["transit_gateway_registrations"] = (
            capo_networkmanager.types.transit_gateway_registration_list._deserialize_json(
                data["TransitGatewayRegistrations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
