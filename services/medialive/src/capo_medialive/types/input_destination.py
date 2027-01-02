"""Generated from Smithy shape ``com.amazonaws.medialive#InputDestination``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_input_destination_route
    import capo_medialive.types.__string
    import capo_medialive.types.input_destination_vpc


class InputDestination(TypedDict, closed=True):
    ip: NotRequired["capo_medialive.types.__string.__string"]
    """The system-generated static IP address of endpoint. It remains fixed for the lifetime of the input."""
    port: NotRequired["capo_medialive.types.__string.__string"]
    """The port number for the input."""
    url: NotRequired["capo_medialive.types.__string.__string"]
    """This represents the endpoint that the customer stream will be pushed to."""
    vpc: NotRequired["capo_medialive.types.input_destination_vpc.InputDestinationVpc"]
    network: NotRequired["capo_medialive.types.__string.__string"]
    """The ID of the attached network."""
    network_routes: NotRequired[
        "capo_medialive.types.__list_of_input_destination_route.__listOfInputDestinationRoute"
    ]
    """If the push input has an input location of ON-PREM it's a requirement to specify what the route of the input is going to be on the customer local network."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InputDestination:
    out: InputDestination = {}  # type: ignore[typeddict-item]
    if data.get("ip") is not None:
        out["ip"] = data["ip"]
    if data.get("port") is not None:
        out["port"] = data["port"]
    if data.get("url") is not None:
        out["url"] = data["url"]
    if data.get("vpc") is not None:
        import capo_medialive.types.input_destination_vpc

        out["vpc"] = capo_medialive.types.input_destination_vpc._deserialize_json(
            data["vpc"]
        )
    if data.get("network") is not None:
        out["network"] = data["network"]
    if data.get("networkRoutes") is not None:
        import capo_medialive.types.__list_of_input_destination_route

        out["network_routes"] = (
            capo_medialive.types.__list_of_input_destination_route._deserialize_json(
                data["networkRoutes"]
            )
        )
    return out
