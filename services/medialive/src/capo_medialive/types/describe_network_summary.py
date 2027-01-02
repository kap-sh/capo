"""Generated from Smithy shape ``com.amazonaws.medialive#DescribeNetworkSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of__string
    import capo_medialive.types.__list_of_ip_pool
    import capo_medialive.types.__list_of_route
    import capo_medialive.types.__string
    import capo_medialive.types.network_state


class DescribeNetworkSummary(TypedDict, closed=True):
    arn: NotRequired["capo_medialive.types.__string.__string"]
    """The ARN of this Network. It is automatically assigned when the Network is created."""
    associated_cluster_ids: NotRequired[
        "capo_medialive.types.__list_of__string.__listOf__string"
    ]
    id: NotRequired["capo_medialive.types.__string.__string"]
    """The ID of the Network. Unique in the AWS account. The ID is the resource-id portion of the ARN."""
    ip_pools: NotRequired["capo_medialive.types.__list_of_ip_pool.__listOfIpPool"]
    """An array of IpPools in your organization's network that identify a collection of IP addresses in your organization's network that are reserved for use in MediaLive Anywhere. MediaLive Anywhere uses these IP addresses for Push inputs (in both Bridge and NAT networks) and for output destinations (only in Bridge networks). Each IpPool specifies one CIDR block."""
    name: NotRequired["capo_medialive.types.__string.__string"]
    """The name that you specified for this Network."""
    routes: NotRequired["capo_medialive.types.__list_of_route.__listOfRoute"]
    """An array of routes that MediaLive Anywhere needs to know about in order to route encoding traffic."""
    state: NotRequired["capo_medialive.types.network_state.NetworkState"]
    """The current state of the Network. Only MediaLive Anywhere can change the state."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeNetworkSummary:
    out: DescribeNetworkSummary = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("associatedClusterIds") is not None:
        import capo_medialive.types.__list_of__string

        out["associated_cluster_ids"] = (
            capo_medialive.types.__list_of__string._deserialize_json(
                data["associatedClusterIds"]
            )
        )
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("ipPools") is not None:
        import capo_medialive.types.__list_of_ip_pool

        out["ip_pools"] = capo_medialive.types.__list_of_ip_pool._deserialize_json(
            data["ipPools"]
        )
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("routes") is not None:
        import capo_medialive.types.__list_of_route

        out["routes"] = capo_medialive.types.__list_of_route._deserialize_json(
            data["routes"]
        )
    if data.get("state") is not None:
        import capo_medialive.types.network_state

        out["state"] = capo_medialive.types.network_state._deserialize_json(
            data["state"]
        )
    return out
