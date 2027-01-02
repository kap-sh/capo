"""Generated from Smithy shape ``com.amazonaws.kafka#BrokerCountUpdateInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__list_of__double


class BrokerCountUpdateInfo(TypedDict, closed=True):
    created_broker_ids: NotRequired[
        "capo_kafka.types.__list_of__double.__listOf__double"
    ]
    """<p>Kafka Broker IDs of brokers being created.</p>"""
    deleted_broker_ids: NotRequired[
        "capo_kafka.types.__list_of__double.__listOf__double"
    ]
    """<p>Kafka Broker IDs of brokers being deleted.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BrokerCountUpdateInfo:
    out: BrokerCountUpdateInfo = {}  # type: ignore[typeddict-item]
    if data.get("createdBrokerIds") is not None:
        import capo_kafka.types.__list_of__double

        out["created_broker_ids"] = (
            capo_kafka.types.__list_of__double._deserialize_json(
                data["createdBrokerIds"]
            )
        )
    if data.get("deletedBrokerIds") is not None:
        import capo_kafka.types.__list_of__double

        out["deleted_broker_ids"] = (
            capo_kafka.types.__list_of__double._deserialize_json(
                data["deletedBrokerIds"]
            )
        )
    return out
