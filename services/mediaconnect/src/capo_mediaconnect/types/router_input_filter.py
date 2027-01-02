"""Generated from Smithy shape ``com.amazonaws.mediaconnect#RouterInputFilter``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_mediaconnect.errors import SerializationError
from capo_mediaconnect.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_mediaconnect.types.router_input_type_list
    import capo_mediaconnect.types.router_network_interface_arn_list
    import capo_mediaconnect.types.routing_scope_list
    import capo_mediaconnect.types.string_list


class RouterInputFilterNameContainsMember(TypedDict, closed=True):
    NameContains: "capo_mediaconnect.types.string_list.StringList"


class RouterInputFilterRegionNamesMember(TypedDict, closed=True):
    RegionNames: "capo_mediaconnect.types.string_list.StringList"


class RouterInputFilterNetworkInterfaceArnsMember(TypedDict, closed=True):
    NetworkInterfaceArns: "capo_mediaconnect.types.router_network_interface_arn_list.RouterNetworkInterfaceArnList"


class RouterInputFilterRoutingScopesMember(TypedDict, closed=True):
    RoutingScopes: "capo_mediaconnect.types.routing_scope_list.RoutingScopeList"


class RouterInputFilterInputTypesMember(TypedDict, closed=True):
    InputTypes: "capo_mediaconnect.types.router_input_type_list.RouterInputTypeList"


RouterInputFilter: TypeAlias = (
    RouterInputFilterNameContainsMember
    | RouterInputFilterRegionNamesMember
    | RouterInputFilterNetworkInterfaceArnsMember
    | RouterInputFilterRoutingScopesMember
    | RouterInputFilterInputTypesMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: RouterInputFilter) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"RouterInputFilter: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "NameContains" in value:
        import capo_mediaconnect.types.string_list

        return {
            "nameContains": capo_mediaconnect.types.string_list._serialize_json(
                value["NameContains"]
            )
        }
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
    elif "InputTypes" in value:
        import capo_mediaconnect.types.router_input_type_list

        return {
            "inputTypes": capo_mediaconnect.types.router_input_type_list._serialize_json(
                value["InputTypes"]
            )
        }
    else:
        raise SerializationError("RouterInputFilter: no variant present")
