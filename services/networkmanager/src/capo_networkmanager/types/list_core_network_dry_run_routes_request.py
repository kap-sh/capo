"""Generated from Smithy shape ``com.amazonaws.networkmanager#ListCoreNetworkDryRunRoutesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.boolean
    import capo_networkmanager.types.constrained_string
    import capo_networkmanager.types.core_network_id
    import capo_networkmanager.types.dry_run_filter_map
    import capo_networkmanager.types.dry_run_route_change_state_list
    import capo_networkmanager.types.dry_run_route_filter_list
    import capo_networkmanager.types.dry_run_route_state_list
    import capo_networkmanager.types.dry_run_route_type_list
    import capo_networkmanager.types.external_region_code
    import capo_networkmanager.types.integer
    import capo_networkmanager.types.max_results
    import capo_networkmanager.types.next_token


class ListCoreNetworkDryRunRoutesRequest(TypedDict, closed=True):
    core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId"
    """<p>The ID of the core network.</p>"""
    edge_location: "capo_networkmanager.types.external_region_code.ExternalRegionCode"
    """<p>The edge location to return routes for.</p>"""
    segment_name: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>The name of the segment to return routes for. You must specify either <code>SegmentName</code> or <code>NetworkFunctionGroupName</code>, but not both.</p>"""
    network_function_group_name: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>The name of the network function group to return routes for. You must specify either <code>SegmentName</code> or <code>NetworkFunctionGroupName</code>, but not both.</p>"""
    policy_version_id: "capo_networkmanager.types.integer.Integer"
    """<p>The ID of the policy version that the dry run was started for.</p>"""
    exact_cidr_matches: NotRequired[
        "capo_networkmanager.types.dry_run_route_filter_list.DryRunRouteFilterList"
    ]
    """<p>The Classless Inter-Domain Routing (CIDR) blocks that the routes must exactly match. You can specify up to 10 values.</p>"""
    longest_prefix_matches: NotRequired[
        "capo_networkmanager.types.dry_run_route_filter_list.DryRunRouteFilterList"
    ]
    """<p>The CIDR blocks for which to return the most specific route (longest prefix match). You can specify up to 10 values.</p>"""
    subnet_of_matches: NotRequired[
        "capo_networkmanager.types.dry_run_route_filter_list.DryRunRouteFilterList"
    ]
    """<p>The CIDR blocks that the CIDR blocks of the routes must be subnets of. You can specify up to 10 values.</p>"""
    supernet_of_matches: NotRequired[
        "capo_networkmanager.types.dry_run_route_filter_list.DryRunRouteFilterList"
    ]
    """<p>The CIDR blocks that the CIDR blocks of the routes must encompass. For example, if you specify 10.24.34.0/23, the results include 10.24.34.0/22. You can specify up to 10 values.</p>"""
    prefix_list_ids: NotRequired[
        "capo_networkmanager.types.dry_run_route_filter_list.DryRunRouteFilterList"
    ]
    """<p>The IDs of the prefix lists that the routes must belong to. You can specify up to 10 values.</p>"""
    states: NotRequired[
        "capo_networkmanager.types.dry_run_route_state_list.DryRunRouteStateList"
    ]
    """<p>The states of the routes to return. You can specify up to 10 values.</p>"""
    types: NotRequired[
        "capo_networkmanager.types.dry_run_route_type_list.DryRunRouteTypeList"
    ]
    """<p>The types of the routes to return. You can specify up to 10 values.</p>"""
    destination_filters: NotRequired[
        "capo_networkmanager.types.dry_run_filter_map.DryRunFilterMap"
    ]
    """<p>Filters the routes by destination. Possible values: <code>TRANSIT_GATEWAY_ATTACHMENT_ID</code>, <code>RESOURCE_ID</code>, or <code>RESOURCE_TYPE</code>. You can specify up to 20 filters, with up to 20 values for each filter.</p>"""
    dry_run_change_states: NotRequired[
        "capo_networkmanager.types.dry_run_route_change_state_list.DryRunRouteChangeStateList"
    ]
    """<p>The change states that the routes must have. For a description of each change state, see <code>NetworkRoute$DryRunChangeState</code>.</p>"""
    is_overlapping_route: NotRequired["capo_networkmanager.types.boolean.Boolean"]
    """<p>Specifies whether to return only overlapping routes.</p>"""
    max_results: NotRequired["capo_networkmanager.types.max_results.MaxResults"]
    """<p>The maximum number of results to return.</p>"""
    next_token: NotRequired["capo_networkmanager.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListCoreNetworkDryRunRoutesRequest) -> dict:
    out: dict = {}
    out["EdgeLocation"] = value["edge_location"]
    if "segment_name" in value:
        out["SegmentName"] = value["segment_name"]
    if "network_function_group_name" in value:
        out["NetworkFunctionGroupName"] = value["network_function_group_name"]
    out["PolicyVersionId"] = value["policy_version_id"]
    if "exact_cidr_matches" in value:
        import capo_networkmanager.types.dry_run_route_filter_list

        out["ExactCidrMatches"] = (
            capo_networkmanager.types.dry_run_route_filter_list.serialize_json(
                value["exact_cidr_matches"]
            )
        )
    if "longest_prefix_matches" in value:
        import capo_networkmanager.types.dry_run_route_filter_list

        out["LongestPrefixMatches"] = (
            capo_networkmanager.types.dry_run_route_filter_list.serialize_json(
                value["longest_prefix_matches"]
            )
        )
    if "subnet_of_matches" in value:
        import capo_networkmanager.types.dry_run_route_filter_list

        out["SubnetOfMatches"] = (
            capo_networkmanager.types.dry_run_route_filter_list.serialize_json(
                value["subnet_of_matches"]
            )
        )
    if "supernet_of_matches" in value:
        import capo_networkmanager.types.dry_run_route_filter_list

        out["SupernetOfMatches"] = (
            capo_networkmanager.types.dry_run_route_filter_list.serialize_json(
                value["supernet_of_matches"]
            )
        )
    if "prefix_list_ids" in value:
        import capo_networkmanager.types.dry_run_route_filter_list

        out["PrefixListIds"] = (
            capo_networkmanager.types.dry_run_route_filter_list.serialize_json(
                value["prefix_list_ids"]
            )
        )
    if "states" in value:
        import capo_networkmanager.types.dry_run_route_state_list

        out["States"] = (
            capo_networkmanager.types.dry_run_route_state_list.serialize_json(
                value["states"]
            )
        )
    if "types" in value:
        import capo_networkmanager.types.dry_run_route_type_list

        out["Types"] = capo_networkmanager.types.dry_run_route_type_list.serialize_json(
            value["types"]
        )
    if "destination_filters" in value:
        import capo_networkmanager.types.dry_run_filter_map

        out["DestinationFilters"] = (
            capo_networkmanager.types.dry_run_filter_map.serialize_json(
                value["destination_filters"]
            )
        )
    if "dry_run_change_states" in value:
        import capo_networkmanager.types.dry_run_route_change_state_list

        out["DryRunChangeStates"] = (
            capo_networkmanager.types.dry_run_route_change_state_list.serialize_json(
                value["dry_run_change_states"]
            )
        )
    if "is_overlapping_route" in value:
        out["IsOverlappingRoute"] = value["is_overlapping_route"]
    return out


def deserialize_json(data: dict) -> ListCoreNetworkDryRunRoutesRequest:
    out: ListCoreNetworkDryRunRoutesRequest = {}  # type: ignore[typeddict-item]
    if data.get("CoreNetworkId") is not None:
        out["core_network_id"] = data["CoreNetworkId"]
    else:
        out["core_network_id"] = ""
    if data.get("EdgeLocation") is not None:
        out["edge_location"] = data["EdgeLocation"]
    else:
        out["edge_location"] = ""
    if data.get("SegmentName") is not None:
        out["segment_name"] = data["SegmentName"]
    if data.get("NetworkFunctionGroupName") is not None:
        out["network_function_group_name"] = data["NetworkFunctionGroupName"]
    if data.get("PolicyVersionId") is not None:
        out["policy_version_id"] = data["PolicyVersionId"]
    else:
        out["policy_version_id"] = 0
    if data.get("ExactCidrMatches") is not None:
        import capo_networkmanager.types.dry_run_route_filter_list

        out["exact_cidr_matches"] = (
            capo_networkmanager.types.dry_run_route_filter_list.deserialize_json(
                data["ExactCidrMatches"]
            )
        )
    if data.get("LongestPrefixMatches") is not None:
        import capo_networkmanager.types.dry_run_route_filter_list

        out["longest_prefix_matches"] = (
            capo_networkmanager.types.dry_run_route_filter_list.deserialize_json(
                data["LongestPrefixMatches"]
            )
        )
    if data.get("SubnetOfMatches") is not None:
        import capo_networkmanager.types.dry_run_route_filter_list

        out["subnet_of_matches"] = (
            capo_networkmanager.types.dry_run_route_filter_list.deserialize_json(
                data["SubnetOfMatches"]
            )
        )
    if data.get("SupernetOfMatches") is not None:
        import capo_networkmanager.types.dry_run_route_filter_list

        out["supernet_of_matches"] = (
            capo_networkmanager.types.dry_run_route_filter_list.deserialize_json(
                data["SupernetOfMatches"]
            )
        )
    if data.get("PrefixListIds") is not None:
        import capo_networkmanager.types.dry_run_route_filter_list

        out["prefix_list_ids"] = (
            capo_networkmanager.types.dry_run_route_filter_list.deserialize_json(
                data["PrefixListIds"]
            )
        )
    if data.get("States") is not None:
        import capo_networkmanager.types.dry_run_route_state_list

        out["states"] = (
            capo_networkmanager.types.dry_run_route_state_list.deserialize_json(
                data["States"]
            )
        )
    if data.get("Types") is not None:
        import capo_networkmanager.types.dry_run_route_type_list

        out["types"] = (
            capo_networkmanager.types.dry_run_route_type_list.deserialize_json(
                data["Types"]
            )
        )
    if data.get("DestinationFilters") is not None:
        import capo_networkmanager.types.dry_run_filter_map

        out["destination_filters"] = (
            capo_networkmanager.types.dry_run_filter_map.deserialize_json(
                data["DestinationFilters"]
            )
        )
    if data.get("DryRunChangeStates") is not None:
        import capo_networkmanager.types.dry_run_route_change_state_list

        out["dry_run_change_states"] = (
            capo_networkmanager.types.dry_run_route_change_state_list.deserialize_json(
                data["DryRunChangeStates"]
            )
        )
    if data.get("IsOverlappingRoute") is not None:
        out["is_overlapping_route"] = data["IsOverlappingRoute"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
