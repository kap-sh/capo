"""Generated from Smithy shape ``com.amazonaws.route53recoverycontrolconfig#Cluster``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_control_config.types.__list_of_cluster_endpoint
    import capo_route53_recovery_control_config.types.__string_min1_max64_pattern_s
    import capo_route53_recovery_control_config.types.__string_min1_max256_pattern_a_za_z09
    import capo_route53_recovery_control_config.types.__string_min12_max12_pattern_d12
    import capo_route53_recovery_control_config.types.network_type
    import capo_route53_recovery_control_config.types.status


class Cluster(TypedDict, closed=True):
    cluster_arn: NotRequired[
        "capo_route53_recovery_control_config.types.__string_min1_max256_pattern_a_za_z09.__stringMin1Max256PatternAZaZ09"
    ]
    """<p>The Amazon Resource Name (ARN) of the cluster.</p>"""
    cluster_endpoints: NotRequired[
        "capo_route53_recovery_control_config.types.__list_of_cluster_endpoint.__listOfClusterEndpoint"
    ]
    """<p>Endpoints for a cluster. Specify one of these endpoints when you want to set or retrieve a routing control state in the cluster.</p> <p>To get or update the routing control state, see the Amazon Route 53 Application Recovery Controller Routing Control Actions.</p>"""
    name: NotRequired[
        "capo_route53_recovery_control_config.types.__string_min1_max64_pattern_s.__stringMin1Max64PatternS"
    ]
    """<p>The name of the cluster.</p>"""
    status: NotRequired["capo_route53_recovery_control_config.types.status.Status"]
    """<p>Deployment status of a resource. Status can be one of the following: PENDING, DEPLOYED, PENDING_DELETION.</p>"""
    owner: NotRequired[
        "capo_route53_recovery_control_config.types.__string_min12_max12_pattern_d12.__stringMin12Max12PatternD12"
    ]
    """<p>The Amazon Web Services account ID of the cluster owner.</p>"""
    network_type: NotRequired[
        "capo_route53_recovery_control_config.types.network_type.NetworkType"
    ]
    """<p>The network type of the cluster. NetworkType can be one of the following: IPV4, DUALSTACK.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Cluster:
    out: Cluster = {}  # type: ignore[typeddict-item]
    if data.get("ClusterArn") is not None:
        out["cluster_arn"] = data["ClusterArn"]
    if data.get("ClusterEndpoints") is not None:
        import capo_route53_recovery_control_config.types.__list_of_cluster_endpoint

        out["cluster_endpoints"] = (
            capo_route53_recovery_control_config.types.__list_of_cluster_endpoint._deserialize_json(
                data["ClusterEndpoints"]
            )
        )
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Status") is not None:
        import capo_route53_recovery_control_config.types.status

        out["status"] = (
            capo_route53_recovery_control_config.types.status._deserialize_json(
                data["Status"]
            )
        )
    if data.get("Owner") is not None:
        out["owner"] = data["Owner"]
    if data.get("NetworkType") is not None:
        import capo_route53_recovery_control_config.types.network_type

        out["network_type"] = (
            capo_route53_recovery_control_config.types.network_type._deserialize_json(
                data["NetworkType"]
            )
        )
    return out
