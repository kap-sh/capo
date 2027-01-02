"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#MskParameters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eventbridgev2.types.msk_acks
    import capo_eventbridgev2.types.msk_client_id
    import capo_eventbridgev2.types.msk_compression
    import capo_eventbridgev2.types.msk_connectivity
    import capo_eventbridgev2.types.msk_header_list
    import capo_eventbridgev2.types.msk_topic_name
    import capo_eventbridgev2.types.string


class MskParameters(TypedDict, closed=True):
    topic_name: "capo_eventbridgev2.types.msk_topic_name.MskTopicName"
    """<p>Name of the Kafka topic events are produced to. Accepts a literal or a JSONata expression resolved once per delivered event.</p>"""
    compression: NotRequired["capo_eventbridgev2.types.msk_compression.MskCompression"]
    """<p>Producer compression codec applied to the record batch. Defaults to NONE.</p>"""
    acks: NotRequired["capo_eventbridgev2.types.msk_acks.MskAcks"]
    """<p>Producer acknowledgement mode. Defaults to ALL.</p>"""
    partition_key: NotRequired["capo_eventbridgev2.types.string.String"]
    """<p>Kafka record key. Accepts a literal or a JSONata expression (e.g. "{% $events.data.customerId %}") resolved once per delivered event; the resolved value selects the destination partition. If you omit it, the producer selects the partition; on an ordered (FIFO) subscriber, EventBridge instead uses the event group ID as the record key to preserve ordering.</p>"""
    headers: NotRequired["capo_eventbridgev2.types.msk_header_list.MskHeaderList"]
    """<p>Kafka record headers attached to each produced record.</p>"""
    client_id: NotRequired["capo_eventbridgev2.types.msk_client_id.MskClientId"]
    """<p>Producer client.id passed to the Kafka broker. Identifies the producer in broker-side logs, metrics, and quota enforcement. A literal, not a JSONata expression: it is a connection-level setting resolved once when the producer is created, not per event. If you do not set it, EventBridge uses the subscriber ARN.</p>"""
    connectivity: "capo_eventbridgev2.types.msk_connectivity.MskConnectivity"
    """<p>How the service connects to the cluster. A cluster can have public access and multi-VPC private connectivity turned on at the same time, so the subscriber names the one to use. That path must be turned on, with IAM access control, on the cluster.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: MskParameters) -> dict:
    out: dict = {}
    out["TopicName"] = value["topic_name"]
    if "compression" in value:
        import capo_eventbridgev2.types.msk_compression

        out["Compression"] = capo_eventbridgev2.types.msk_compression._serialize_cbor(
            value["compression"]
        )
    if "acks" in value:
        import capo_eventbridgev2.types.msk_acks

        out["Acks"] = capo_eventbridgev2.types.msk_acks._serialize_cbor(value["acks"])
    if "partition_key" in value:
        out["PartitionKey"] = value["partition_key"]
    if "headers" in value:
        import capo_eventbridgev2.types.msk_header_list

        out["Headers"] = capo_eventbridgev2.types.msk_header_list._serialize_cbor(
            value["headers"]
        )
    if "client_id" in value:
        out["ClientId"] = value["client_id"]
    import capo_eventbridgev2.types.msk_connectivity

    out["Connectivity"] = capo_eventbridgev2.types.msk_connectivity._serialize_cbor(
        value["connectivity"]
    )
    return out


def _deserialize_cbor(data: dict) -> MskParameters:
    out: MskParameters = {}  # type: ignore[typeddict-item]
    if data.get("TopicName") is not None:
        out["topic_name"] = data["TopicName"]
    else:
        out["topic_name"] = ""
    if data.get("Compression") is not None:
        import capo_eventbridgev2.types.msk_compression

        out["compression"] = capo_eventbridgev2.types.msk_compression._deserialize_cbor(
            data["Compression"]
        )
    if data.get("Acks") is not None:
        import capo_eventbridgev2.types.msk_acks

        out["acks"] = capo_eventbridgev2.types.msk_acks._deserialize_cbor(data["Acks"])
    if data.get("PartitionKey") is not None:
        out["partition_key"] = data["PartitionKey"]
    if data.get("Headers") is not None:
        import capo_eventbridgev2.types.msk_header_list

        out["headers"] = capo_eventbridgev2.types.msk_header_list._deserialize_cbor(
            data["Headers"]
        )
    if data.get("ClientId") is not None:
        out["client_id"] = data["ClientId"]
    if data.get("Connectivity") is not None:
        import capo_eventbridgev2.types.msk_connectivity

        out["connectivity"] = (
            capo_eventbridgev2.types.msk_connectivity._deserialize_cbor(
                data["Connectivity"]
            )
        )
    else:
        import typing

        out["connectivity"] = typing.cast(
            "capo_eventbridgev2.types.msk_connectivity.MskConnectivity", ""
        )
    return out
