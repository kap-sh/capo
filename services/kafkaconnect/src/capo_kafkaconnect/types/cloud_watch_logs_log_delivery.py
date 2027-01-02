"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#CloudWatchLogsLogDelivery``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.__boolean
    import capo_kafkaconnect.types.__string


class CloudWatchLogsLogDelivery(TypedDict, closed=True):
    enabled: "capo_kafkaconnect.types.__boolean.__boolean"
    """<p>Whether log delivery to Amazon CloudWatch Logs is enabled.</p>"""
    log_group: NotRequired["capo_kafkaconnect.types.__string.__string"]
    """<p>The name of the CloudWatch log group that is the destination for log delivery.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CloudWatchLogsLogDelivery) -> dict:
    out: dict = {}
    out["enabled"] = value.get("enabled", False)
    if "log_group" in value:
        out["logGroup"] = value["log_group"]
    return out
