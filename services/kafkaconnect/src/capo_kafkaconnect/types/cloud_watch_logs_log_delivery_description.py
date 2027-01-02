"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#CloudWatchLogsLogDeliveryDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.__boolean
    import capo_kafkaconnect.types.__string


class CloudWatchLogsLogDeliveryDescription(TypedDict, closed=True):
    enabled: "capo_kafkaconnect.types.__boolean.__boolean"
    """<p>Whether log delivery to Amazon CloudWatch Logs is enabled.</p>"""
    log_group: NotRequired["capo_kafkaconnect.types.__string.__string"]
    """<p>The name of the CloudWatch log group that is the destination for log delivery.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CloudWatchLogsLogDeliveryDescription:
    out: CloudWatchLogsLogDeliveryDescription = {}  # type: ignore[typeddict-item]
    if data.get("enabled") is not None:
        out["enabled"] = data["enabled"]
    else:
        out["enabled"] = False
    if data.get("logGroup") is not None:
        out["log_group"] = data["logGroup"]
    return out
