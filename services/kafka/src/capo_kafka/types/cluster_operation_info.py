"""Generated from Smithy shape ``com.amazonaws.kafka#ClusterOperationInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__list_of_cluster_operation_step
    import capo_kafka.types.__string
    import capo_kafka.types.__timestamp_iso8601
    import capo_kafka.types.broker_type_upgrade_info
    import capo_kafka.types.error_info
    import capo_kafka.types.mutable_cluster_info
    import capo_kafka.types.vpc_connection_info


class ClusterOperationInfo(TypedDict, closed=True):
    broker_type_upgrade_info: NotRequired[
        "capo_kafka.types.broker_type_upgrade_info.BrokerTypeUpgradeInfo"
    ]
    """<p>Topic reassignment details of the UpdateBrokerType operation that started an upgrade from Standard brokers to Express brokers.</p>"""
    client_request_id: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The ID of the API request that triggered this operation.</p>"""
    cluster_arn: NotRequired["capo_kafka.types.__string.__string"]
    """<p>ARN of the cluster.</p>"""
    creation_time: NotRequired[
        "capo_kafka.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The time that the operation was created.</p>"""
    end_time: NotRequired["capo_kafka.types.__timestamp_iso8601.__timestampIso8601"]
    """<p>The time at which the operation finished.</p>"""
    error_info: NotRequired["capo_kafka.types.error_info.ErrorInfo"]
    """<p>Describes the error if the operation fails.</p>"""
    operation_arn: NotRequired["capo_kafka.types.__string.__string"]
    """<p>ARN of the cluster operation.</p>"""
    operation_state: NotRequired["capo_kafka.types.__string.__string"]
    """<p>State of the cluster operation.</p>"""
    operation_steps: NotRequired[
        "capo_kafka.types.__list_of_cluster_operation_step.__listOfClusterOperationStep"
    ]
    """<p>Steps completed during the operation.</p>"""
    operation_type: NotRequired["capo_kafka.types.__string.__string"]
    """<p>Type of the cluster operation.</p>"""
    source_cluster_info: NotRequired[
        "capo_kafka.types.mutable_cluster_info.MutableClusterInfo"
    ]
    """<p>Information about cluster attributes before a cluster is updated.</p>"""
    target_cluster_info: NotRequired[
        "capo_kafka.types.mutable_cluster_info.MutableClusterInfo"
    ]
    """<p>Information about cluster attributes after a cluster is updated.</p>"""
    vpc_connection_info: NotRequired[
        "capo_kafka.types.vpc_connection_info.VpcConnectionInfo"
    ]
    """<p>Description of the VPC connection for CreateVpcConnection and DeleteVpcConnection operations.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ClusterOperationInfo) -> dict:
    out: dict = {}
    if "broker_type_upgrade_info" in value:
        import capo_kafka.types.broker_type_upgrade_info

        out["brokerTypeUpgradeInfo"] = (
            capo_kafka.types.broker_type_upgrade_info.serialize_json(
                value["broker_type_upgrade_info"]
            )
        )
    if "client_request_id" in value:
        out["clientRequestId"] = value["client_request_id"]
    if "cluster_arn" in value:
        out["clusterArn"] = value["cluster_arn"]
    if "creation_time" in value:
        import capo_kafka.types.__timestamp_iso8601

        out["creationTime"] = capo_kafka.types.__timestamp_iso8601.serialize_json(
            value["creation_time"]
        )
    if "end_time" in value:
        import capo_kafka.types.__timestamp_iso8601

        out["endTime"] = capo_kafka.types.__timestamp_iso8601.serialize_json(
            value["end_time"]
        )
    if "error_info" in value:
        import capo_kafka.types.error_info

        out["errorInfo"] = capo_kafka.types.error_info.serialize_json(
            value["error_info"]
        )
    if "operation_arn" in value:
        out["operationArn"] = value["operation_arn"]
    if "operation_state" in value:
        out["operationState"] = value["operation_state"]
    if "operation_steps" in value:
        import capo_kafka.types.__list_of_cluster_operation_step

        out["operationSteps"] = (
            capo_kafka.types.__list_of_cluster_operation_step.serialize_json(
                value["operation_steps"]
            )
        )
    if "operation_type" in value:
        out["operationType"] = value["operation_type"]
    if "source_cluster_info" in value:
        import capo_kafka.types.mutable_cluster_info

        out["sourceClusterInfo"] = capo_kafka.types.mutable_cluster_info.serialize_json(
            value["source_cluster_info"]
        )
    if "target_cluster_info" in value:
        import capo_kafka.types.mutable_cluster_info

        out["targetClusterInfo"] = capo_kafka.types.mutable_cluster_info.serialize_json(
            value["target_cluster_info"]
        )
    if "vpc_connection_info" in value:
        import capo_kafka.types.vpc_connection_info

        out["vpcConnectionInfo"] = capo_kafka.types.vpc_connection_info.serialize_json(
            value["vpc_connection_info"]
        )
    return out


def deserialize_json(data: dict) -> ClusterOperationInfo:
    out: ClusterOperationInfo = {}  # type: ignore[typeddict-item]
    if data.get("brokerTypeUpgradeInfo") is not None:
        import capo_kafka.types.broker_type_upgrade_info

        out["broker_type_upgrade_info"] = (
            capo_kafka.types.broker_type_upgrade_info.deserialize_json(
                data["brokerTypeUpgradeInfo"]
            )
        )
    if data.get("clientRequestId") is not None:
        out["client_request_id"] = data["clientRequestId"]
    if data.get("clusterArn") is not None:
        out["cluster_arn"] = data["clusterArn"]
    if data.get("creationTime") is not None:
        import capo_kafka.types.__timestamp_iso8601

        out["creation_time"] = capo_kafka.types.__timestamp_iso8601.deserialize_json(
            data["creationTime"]
        )
    if data.get("endTime") is not None:
        import capo_kafka.types.__timestamp_iso8601

        out["end_time"] = capo_kafka.types.__timestamp_iso8601.deserialize_json(
            data["endTime"]
        )
    if data.get("errorInfo") is not None:
        import capo_kafka.types.error_info

        out["error_info"] = capo_kafka.types.error_info.deserialize_json(
            data["errorInfo"]
        )
    if data.get("operationArn") is not None:
        out["operation_arn"] = data["operationArn"]
    if data.get("operationState") is not None:
        out["operation_state"] = data["operationState"]
    if data.get("operationSteps") is not None:
        import capo_kafka.types.__list_of_cluster_operation_step

        out["operation_steps"] = (
            capo_kafka.types.__list_of_cluster_operation_step.deserialize_json(
                data["operationSteps"]
            )
        )
    if data.get("operationType") is not None:
        out["operation_type"] = data["operationType"]
    if data.get("sourceClusterInfo") is not None:
        import capo_kafka.types.mutable_cluster_info

        out["source_cluster_info"] = (
            capo_kafka.types.mutable_cluster_info.deserialize_json(
                data["sourceClusterInfo"]
            )
        )
    if data.get("targetClusterInfo") is not None:
        import capo_kafka.types.mutable_cluster_info

        out["target_cluster_info"] = (
            capo_kafka.types.mutable_cluster_info.deserialize_json(
                data["targetClusterInfo"]
            )
        )
    if data.get("vpcConnectionInfo") is not None:
        import capo_kafka.types.vpc_connection_info

        out["vpc_connection_info"] = (
            capo_kafka.types.vpc_connection_info.deserialize_json(
                data["vpcConnectionInfo"]
            )
        )
    return out
