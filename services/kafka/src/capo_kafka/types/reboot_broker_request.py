"""Generated from Smithy shape ``com.amazonaws.kafka#RebootBrokerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__list_of__string
    import capo_kafka.types.__string


class RebootBrokerRequest(TypedDict, closed=True):
    broker_ids: NotRequired["capo_kafka.types.__list_of__string.__listOf__string"]
    """<p>The list of broker IDs to be rebooted. The reboot-broker operation supports rebooting one broker at a time.</p>"""
    cluster_arn: "capo_kafka.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) of the cluster to be updated.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RebootBrokerRequest) -> dict:
    out: dict = {}
    if "broker_ids" in value:
        import capo_kafka.types.__list_of__string

        out["brokerIds"] = capo_kafka.types.__list_of__string._serialize_json(
            value["broker_ids"]
        )
    return out
