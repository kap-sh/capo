"""Generated from Smithy shape ``com.amazonaws.mediaconnect#RouterOutputFilter``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_mediaconnect.errors import SerializationError
from capo_mediaconnect.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_mediaconnect.types.router_input_arn_list
    import capo_mediaconnect.types.router_network_interface_arn_list
    import capo_mediaconnect.types.router_output_type_list
    import capo_mediaconnect.types.routing_scope_list
    import capo_mediaconnect.types.string_list


class RouterOutputFilterRegionNamesMember(TypedDict, closed=True):
    RegionNames: "capo_mediaconnect.types.string_list.StringList"


class RouterOutputFilterNetworkInterfaceArnsMember(TypedDict, closed=True):
    NetworkInterfaceArns: "capo_mediaconnect.types.router_network_interface_arn_list.RouterNetworkInterfaceArnList"


class RouterOutputFilterRoutingScopesMember(TypedDict, closed=True):
    RoutingScopes: "capo_mediaconnect.types.routing_scope_list.RoutingScopeList"


class RouterOutputFilterOutputTypesMember(TypedDict, closed=True):
    OutputTypes: "capo_mediaconnect.types.router_output_type_list.RouterOutputTypeList"


class RouterOutputFilterRoutedInputArnsMember(TypedDict, closed=True):
    RoutedInputArns: "capo_mediaconnect.types.router_input_arn_list.RouterInputArnList"


class RouterOutputFilterNameContainsMember(TypedDict, closed=True):
    NameContains: "capo_mediaconnect.types.string_list.StringList"


RouterOutputFilter: TypeAlias = (
    RouterOutputFilterRegionNamesMember
    | RouterOutputFilterNetworkInterfaceArnsMember
    | RouterOutputFilterRoutingScopesMember
    | RouterOutputFilterOutputTypesMember
    | RouterOutputFilterRoutedInputArnsMember
    | RouterOutputFilterNameContainsMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: RouterOutputFilter) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"RouterOutputFilter: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "RegionNames" in value:
        import capo_mediaconnect.types.string_list

        return {
            "regionNames": capo_mediaconnect.types.string_list._serialize_json(
                value["RegionNames"]
            )
        }
    elif "NetworkInterfaceArns" in value:
        import capo_mediaconnect.types.router_network_interface_arn_list

        return {
            "networkInterfaceArns": capo_mediaconnect.types.router_network_interface_arn_list._serialize_json(
                value["NetworkInterfaceArns"]
            )
        }
    elif "RoutingScopes" in value:
        import capo_mediaconnect.types.routing_scope_list

        return {
            "routingScopes": capo_mediaconnect.types.routing_scope_list._serialize_json(
                value["RoutingScopes"]
            )
        }
    elif "OutputTypes" in value:
        import capo_mediaconnect.types.router_output_type_list

        return {
            "outputTypes": capo_mediaconnect.types.router_output_type_list._serialize_json(
                value["OutputTypes"]
            )
        }
    elif "RoutedInputArns" in value:
        import capo_mediaconnect.types.router_input_arn_list

        return {
            "routedInputArns": capo_mediaconnect.types.router_input_arn_list._serialize_json(
                value["RoutedInputArns"]
            )
        }
    elif "NameContains" in value:
        import capo_mediaconnect.types.string_list

        return {
            "nameContains": capo_mediaconnect.types.string_list._serialize_json(
                value["NameContains"]
            )
        }
    else:
        raise SerializationError("RouterOutputFilter: no variant present")
