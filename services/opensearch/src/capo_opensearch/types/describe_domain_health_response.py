"""Generated from Smithy shape ``com.amazonaws.opensearch#DescribeDomainHealthResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.boolean
    import capo_opensearch.types.domain_health
    import capo_opensearch.types.domain_state
    import capo_opensearch.types.environment_info_list
    import capo_opensearch.types.master_node_status
    import capo_opensearch.types.number_of_a_zs
    import capo_opensearch.types.number_of_nodes
    import capo_opensearch.types.number_of_shards


class DescribeDomainHealthResponse(TypedDict, closed=True):
    domain_state: NotRequired["capo_opensearch.types.domain_state.DomainState"]
    """<p>The current state of the domain.</p> <ul> <li> <p> <code>Processing</code> - The domain has updates in progress.</p> </li> <li> <p> <code>Active</code> - Requested changes have been processed and deployed to the domain.</p> </li> </ul>"""
    availability_zone_count: NotRequired[
        "capo_opensearch.types.number_of_a_zs.NumberOfAZs"
    ]
    """<p>The number of Availability Zones configured for the domain. If the service is unable to fetch this information, it will return <code>NotAvailable</code>.</p>"""
    active_availability_zone_count: NotRequired[
        "capo_opensearch.types.number_of_a_zs.NumberOfAZs"
    ]
    """<p>The number of active Availability Zones configured for the domain. If the service is unable to fetch this information, it will return <code>NotAvailable</code>.</p>"""
    stand_by_availability_zone_count: NotRequired[
        "capo_opensearch.types.number_of_a_zs.NumberOfAZs"
    ]
    """<p>The number of standby Availability Zones configured for the domain. If the service is unable to fetch this information, it will return <code>NotAvailable</code>.</p>"""
    data_node_count: NotRequired["capo_opensearch.types.number_of_nodes.NumberOfNodes"]
    """<p>The number of data nodes configured for the domain. If the service is unable to fetch this information, it will return <code>NotAvailable</code>.</p>"""
    dedicated_master: NotRequired["capo_opensearch.types.boolean.Boolean"]
    """<p>A boolean that indicates if dedicated master nodes are activated for the domain.</p>"""
    master_eligible_node_count: NotRequired[
        "capo_opensearch.types.number_of_nodes.NumberOfNodes"
    ]
    """<p>The number of nodes that can be elected as a master node. If dedicated master nodes is turned on, this value is the number of dedicated master nodes configured for the domain. If the service is unable to fetch this information, it will return <code>NotAvailable</code>.</p>"""
    warm_node_count: NotRequired["capo_opensearch.types.number_of_nodes.NumberOfNodes"]
    """<p>The number of warm nodes configured for the domain.</p>"""
    master_node: NotRequired[
        "capo_opensearch.types.master_node_status.MasterNodeStatus"
    ]
    """<p>Indicates whether the domain has an elected master node.</p> <ul> <li> <p> <b>Available</b> - The domain has an elected master node.</p> </li> <li> <p> <b>UnAvailable</b> - The master node hasn't yet been elected, and a quorum to elect a new master node hasn't been reached.</p> </li> </ul>"""
    cluster_health: NotRequired["capo_opensearch.types.domain_health.DomainHealth"]
    """<p>The current health status of your cluster.</p> <ul> <li> <p> <code>Red</code> - At least one primary shard is not allocated to any node.</p> </li> <li> <p> <code>Yellow</code> - All primary shards are allocated to nodes, but some replicas aren’t.</p> </li> <li> <p> <code>Green</code> - All primary shards and their replicas are allocated to nodes.</p> </li> <li> <p> <code>NotAvailable</code> - Unable to retrieve cluster health.</p> </li> </ul>"""
    total_shards: NotRequired["capo_opensearch.types.number_of_shards.NumberOfShards"]
    """<p>The total number of primary and replica shards for the domain.</p>"""
    total_un_assigned_shards: NotRequired[
        "capo_opensearch.types.number_of_shards.NumberOfShards"
    ]
    """<p>The total number of primary and replica shards not allocated to any of the nodes for the cluster.</p>"""
    environment_information: NotRequired[
        "capo_opensearch.types.environment_info_list.EnvironmentInfoList"
    ]
    """<p>A list of <code>EnvironmentInfo</code> for the domain. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeDomainHealthResponse:
    out: DescribeDomainHealthResponse = {}  # type: ignore[typeddict-item]
    if data.get("DomainState") is not None:
        import capo_opensearch.types.domain_state

        out["domain_state"] = capo_opensearch.types.domain_state._deserialize_json(
            data["DomainState"]
        )
    if data.get("AvailabilityZoneCount") is not None:
        out["availability_zone_count"] = data["AvailabilityZoneCount"]
    if data.get("ActiveAvailabilityZoneCount") is not None:
        out["active_availability_zone_count"] = data["ActiveAvailabilityZoneCount"]
    if data.get("StandByAvailabilityZoneCount") is not None:
        out["stand_by_availability_zone_count"] = data["StandByAvailabilityZoneCount"]
    if data.get("DataNodeCount") is not None:
        out["data_node_count"] = data["DataNodeCount"]
    if data.get("DedicatedMaster") is not None:
        out["dedicated_master"] = data["DedicatedMaster"]
    if data.get("MasterEligibleNodeCount") is not None:
        out["master_eligible_node_count"] = data["MasterEligibleNodeCount"]
    if data.get("WarmNodeCount") is not None:
        out["warm_node_count"] = data["WarmNodeCount"]
    if data.get("MasterNode") is not None:
        import capo_opensearch.types.master_node_status

        out["master_node"] = capo_opensearch.types.master_node_status._deserialize_json(
            data["MasterNode"]
        )
    if data.get("ClusterHealth") is not None:
        import capo_opensearch.types.domain_health

        out["cluster_health"] = capo_opensearch.types.domain_health._deserialize_json(
            data["ClusterHealth"]
        )
    if data.get("TotalShards") is not None:
        out["total_shards"] = data["TotalShards"]
    if data.get("TotalUnAssignedShards") is not None:
        out["total_un_assigned_shards"] = data["TotalUnAssignedShards"]
    if data.get("EnvironmentInformation") is not None:
        import capo_opensearch.types.environment_info_list

        out["environment_information"] = (
            capo_opensearch.types.environment_info_list._deserialize_json(
                data["EnvironmentInformation"]
            )
        )
    return out
