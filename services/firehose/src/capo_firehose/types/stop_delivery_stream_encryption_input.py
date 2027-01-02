"""Generated from Smithy shape ``com.amazonaws.firehose#StopDeliveryStreamEncryptionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_firehose.types.delivery_stream_name


class StopDeliveryStreamEncryptionInput(TypedDict, closed=True):
    delivery_stream_name: "capo_firehose.types.delivery_stream_name.DeliveryStreamName"
    """<p>The name of the Firehose stream for which you want to disable server-side encryption (SSE).</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StopDeliveryStreamEncryptionInput) -> dict:
    out: dict = {}
    out["DeliveryStreamName"] = value["delivery_stream_name"]
    return out
