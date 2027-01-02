"""Generated from Smithy shape ``com.amazonaws.elasticache#KinesisFirehoseDestinationDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.string


class KinesisFirehoseDestinationDetails(TypedDict, closed=True):
    delivery_stream: NotRequired["capo_elasticache.types.string.String"]
    """<p>The name of the Kinesis Data Firehose delivery stream.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: KinesisFirehoseDestinationDetails, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "delivery_stream" in value:
        pairs.append((f"{key_prefix}DeliveryStream", str(value["delivery_stream"])))


def _deserialize_query(el: Element) -> KinesisFirehoseDestinationDetails:
    out: KinesisFirehoseDestinationDetails = {}  # type: ignore[typeddict-item]
    child_delivery_stream = el.find("DeliveryStream")
    if child_delivery_stream is not None:
        out["delivery_stream"] = str(child_delivery_stream.text or "")
    return out
