"""Generated from Smithy shape ``com.amazonaws.mediaconnect#CreateRouterNetworkInterfaceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.__map_of_string
    import capo_mediaconnect.types.client_token
    import capo_mediaconnect.types.router_network_interface_configuration


class CreateRouterNetworkInterfaceRequest(TypedDict, closed=True):
    name: "str"
    """<p>The name of the router network interface.</p>"""
    configuration: "capo_mediaconnect.types.router_network_interface_configuration.RouterNetworkInterfaceConfiguration"
    """<p>The configuration settings for the router network interface.</p>"""
    region_name: NotRequired["str"]
    """<p>The Amazon Web Services Region for the router network interface. Defaults to the current region if not specified.</p>"""
    tags: NotRequired["capo_mediaconnect.types.__map_of_string.__mapOfString"]
    """<p>Key-value pairs that can be used to tag and organize this router network interface.</p>"""
    client_token: NotRequired["capo_mediaconnect.types.client_token.ClientToken"]
    """<p>A unique identifier for the request to ensure idempotency.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateRouterNetworkInterfaceRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    import capo_mediaconnect.types.router_network_interface_configuration

    out["configuration"] = (
        capo_mediaconnect.types.router_network_interface_configuration._serialize_json(
            value["configuration"]
        )
    )
    if "region_name" in value:
        out["regionName"] = value["region_name"]
    if "tags" in value:
        import capo_mediaconnect.types.__map_of_string

        out["tags"] = capo_mediaconnect.types.__map_of_string._serialize_json(
            value["tags"]
        )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out
