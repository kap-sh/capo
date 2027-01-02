"""Generated from Smithy shape ``com.amazonaws.kafka#ClusterOperationV2Serverless``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.serverless_connectivity_info
    import capo_kafka.types.vpc_connection_info_serverless


class ClusterOperationV2Serverless(TypedDict, closed=True):
    source_cluster_info: NotRequired[
        "capo_kafka.types.serverless_connectivity_info.ServerlessConnectivityInfo"
    ]
    """<p>Describes the cluster's attributes before any updates are applied. For example, networkType, which can be either IPv4 or DUAL.</p>"""
    target_cluster_info: NotRequired[
        "capo_kafka.types.serverless_connectivity_info.ServerlessConnectivityInfo"
    ]
    """<p>Describes the cluster's attributes after any updates are applied. For example, networkType, which can be either IPv4 or DUAL.</p>"""
    vpc_connection_info: NotRequired[
        "capo_kafka.types.vpc_connection_info_serverless.VpcConnectionInfoServerless"
    ]
    """<p>Description of the VPC connection for CreateVpcConnection and DeleteVpcConnection operations.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ClusterOperationV2Serverless:
    out: ClusterOperationV2Serverless = {}  # type: ignore[typeddict-item]
    if data.get("sourceClusterInfo") is not None:
        import capo_kafka.types.serverless_connectivity_info

        out["source_cluster_info"] = (
            capo_kafka.types.serverless_connectivity_info._deserialize_json(
                data["sourceClusterInfo"]
            )
        )
    if data.get("targetClusterInfo") is not None:
        import capo_kafka.types.serverless_connectivity_info

        out["target_cluster_info"] = (
            capo_kafka.types.serverless_connectivity_info._deserialize_json(
                data["targetClusterInfo"]
            )
        )
    if data.get("vpcConnectionInfo") is not None:
        import capo_kafka.types.vpc_connection_info_serverless

        out["vpc_connection_info"] = (
            capo_kafka.types.vpc_connection_info_serverless._deserialize_json(
                data["vpcConnectionInfo"]
            )
        )
    return out
