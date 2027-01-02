"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#PutLoggingOptionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iotfleetwise.types.cloud_watch_log_delivery_options


class PutLoggingOptionsRequest(TypedDict, closed=True):
    cloud_watch_log_delivery: "capo_iotfleetwise.types.cloud_watch_log_delivery_options.CloudWatchLogDeliveryOptions"
    """<p>Creates or updates the log delivery option to Amazon CloudWatch Logs.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: PutLoggingOptionsRequest) -> dict:
    out: dict = {}
    import capo_iotfleetwise.types.cloud_watch_log_delivery_options

    out["cloudWatchLogDelivery"] = (
        capo_iotfleetwise.types.cloud_watch_log_delivery_options._serialize_aws_json_1_0(
            value["cloud_watch_log_delivery"]
        )
    )
    return out
