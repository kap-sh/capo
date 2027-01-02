"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#FirehoseLogDeliveryDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.__boolean
    import capo_kafkaconnect.types.__string


class FirehoseLogDeliveryDescription(TypedDict, closed=True):
    delivery_stream: NotRequired["capo_kafkaconnect.types.__string.__string"]
    """<p>The name of the Kinesis Data Firehose delivery stream that is the destination for log delivery.</p>"""
    enabled: "capo_kafkaconnect.types.__boolean.__boolean"
    """<p>Specifies whether connector logs get delivered to Amazon Kinesis Data Firehose.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FirehoseLogDeliveryDescription:
    out: FirehoseLogDeliveryDescription = {}  # type: ignore[typeddict-item]
    if data.get("deliveryStream") is not None:
        out["delivery_stream"] = data["deliveryStream"]
    if data.get("enabled") is not None:
        out["enabled"] = data["enabled"]
    else:
        out["enabled"] = False
    return out
