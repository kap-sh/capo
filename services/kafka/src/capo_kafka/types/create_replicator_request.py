"""Generated from Smithy shape ``com.amazonaws.kafka#CreateReplicatorRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__list_of_kafka_cluster
    import capo_kafka.types.__list_of_replication_info
    import capo_kafka.types.__map_of__string
    import capo_kafka.types.__string
    import capo_kafka.types.__string_max1024
    import capo_kafka.types.__string_min1_max128_pattern09_a_za_z09_a_za_z0
    import capo_kafka.types.log_delivery


class CreateReplicatorRequest(TypedDict, closed=True):
    description: NotRequired["capo_kafka.types.__string_max1024.__stringMax1024"]
    """<p>A summary description of the replicator.</p>"""
    kafka_clusters: NotRequired[
        "capo_kafka.types.__list_of_kafka_cluster.__listOfKafkaCluster"
    ]
    """<p>Kafka Clusters to use in setting up sources / targets for replication.</p>"""
    replication_info_list: NotRequired[
        "capo_kafka.types.__list_of_replication_info.__listOfReplicationInfo"
    ]
    """<p>A list of replication configurations, where each configuration targets a given source cluster to target cluster replication flow.</p>"""
    replicator_name: NotRequired[
        "capo_kafka.types.__string_min1_max128_pattern09_a_za_z09_a_za_z0.__stringMin1Max128Pattern09AZaZ09AZaZ0"
    ]
    """<p>The name of the replicator. Alpha-numeric characters with '-' are allowed.</p>"""
    service_execution_role_arn: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The ARN of the IAM role used by the replicator to access resources in the customer's account (e.g source and target clusters)</p>"""
    tags: NotRequired["capo_kafka.types.__map_of__string.__mapOf__string"]
    """<p>List of tags to attach to created Replicator.</p>"""
    log_delivery: NotRequired["capo_kafka.types.log_delivery.LogDelivery"]
    """<p>Configuration for delivering replicator logs to customer destinations.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateReplicatorRequest) -> dict:
    out: dict = {}
    if "description" in value:
        out["description"] = value["description"]
    if "kafka_clusters" in value:
        import capo_kafka.types.__list_of_kafka_cluster

        out["kafkaClusters"] = capo_kafka.types.__list_of_kafka_cluster._serialize_json(
            value["kafka_clusters"]
        )
    if "replication_info_list" in value:
        import capo_kafka.types.__list_of_replication_info

        out["replicationInfoList"] = (
            capo_kafka.types.__list_of_replication_info._serialize_json(
                value["replication_info_list"]
            )
        )
    if "replicator_name" in value:
        out["replicatorName"] = value["replicator_name"]
    if "service_execution_role_arn" in value:
        out["serviceExecutionRoleArn"] = value["service_execution_role_arn"]
    if "tags" in value:
        import capo_kafka.types.__map_of__string

        out["tags"] = capo_kafka.types.__map_of__string._serialize_json(value["tags"])
    if "log_delivery" in value:
        import capo_kafka.types.log_delivery

        out["logDelivery"] = capo_kafka.types.log_delivery._serialize_json(
            value["log_delivery"]
        )
    return out
