"""Generated from Smithy shape ``com.amazonaws.directconnect#RouteFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_direct_connect.types.address_family
    import capo_direct_connect.types.as_path_list
    import capo_direct_connect.types.community_list
    import capo_direct_connect.types.route_direction
    import capo_direct_connect.types.route_filter_cidr_string_list


class RouteFilters(TypedDict, closed=True):
    route_direction: NotRequired[
        "capo_direct_connect.types.route_direction.RouteDirection"
    ]
    """<p>The direction of the routes to return.</p> <p>The valid values are <code>accepted</code> (routes received from the customer network) and <code>advertised</code> (routes advertised to the customer network).</p>"""
    address_family: NotRequired[
        "capo_direct_connect.types.address_family.AddressFamily"
    ]
    """<p>The address family of the routes to return.</p> <p>The valid values are <code>ipv4</code> and <code>ipv6</code>.</p>"""
    cidrs: NotRequired[
        "capo_direct_connect.types.route_filter_cidr_string_list.RouteFilterCidrStringList"
    ]
    """<p>The CIDRs (prefixes) used to filter the routes. You can specify up to 10 CIDRs.</p>"""
    as_path: NotRequired["capo_direct_connect.types.as_path_list.AsPathList"]
    """<p>The autonomous system (AS) numbers used to filter the routes by their AS path.</p>"""
    communities: NotRequired["capo_direct_connect.types.community_list.CommunityList"]
    """<p>The BGP communities used to filter the routes.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RouteFilters) -> dict:
    out: dict = {}
    if "route_direction" in value:
        import capo_direct_connect.types.route_direction

        out["routeDirection"] = (
            capo_direct_connect.types.route_direction._serialize_aws_json_1_1(
                value["route_direction"]
            )
        )
    if "address_family" in value:
        import capo_direct_connect.types.address_family

        out["addressFamily"] = (
            capo_direct_connect.types.address_family._serialize_aws_json_1_1(
                value["address_family"]
            )
        )
    if "cidrs" in value:
        import capo_direct_connect.types.route_filter_cidr_string_list

        out["cidrs"] = (
            capo_direct_connect.types.route_filter_cidr_string_list._serialize_aws_json_1_1(
                value["cidrs"]
            )
        )
    if "as_path" in value:
        import capo_direct_connect.types.as_path_list

        out["asPath"] = capo_direct_connect.types.as_path_list._serialize_aws_json_1_1(
            value["as_path"]
        )
    if "communities" in value:
        import capo_direct_connect.types.community_list

        out["communities"] = (
            capo_direct_connect.types.community_list._serialize_aws_json_1_1(
                value["communities"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RouteFilters) -> dict:
    out: dict = {}
    if "route_direction" in value:
        import capo_direct_connect.types.route_direction

        out["routeDirection"] = (
            capo_direct_connect.types.route_direction._serialize_cbor(
                value["route_direction"]
            )
        )
    if "address_family" in value:
        import capo_direct_connect.types.address_family

        out["addressFamily"] = capo_direct_connect.types.address_family._serialize_cbor(
            value["address_family"]
        )
    if "cidrs" in value:
        import capo_direct_connect.types.route_filter_cidr_string_list

        out["cidrs"] = (
            capo_direct_connect.types.route_filter_cidr_string_list._serialize_cbor(
                value["cidrs"]
            )
        )
    if "as_path" in value:
        import capo_direct_connect.types.as_path_list

        out["asPath"] = capo_direct_connect.types.as_path_list._serialize_cbor(
            value["as_path"]
        )
    if "communities" in value:
        import capo_direct_connect.types.community_list

        out["communities"] = capo_direct_connect.types.community_list._serialize_cbor(
            value["communities"]
        )
    return out
