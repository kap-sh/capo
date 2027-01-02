"""Generated from Smithy shape ``com.amazonaws.amplifygen3#AccessLogConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.cloud_watch_logs_delivery_config
    import capo_amplifygen3.types.s3_delivery_config


class AccessLogConfig(TypedDict, closed=True):
    cloud_watch_logs_config: NotRequired[
        "capo_amplifygen3.types.cloud_watch_logs_delivery_config.CloudWatchLogsDeliveryConfig"
    ]
    """<p>The Amazon CloudWatch Logs delivery settings.</p>"""
    s3_config: NotRequired["capo_amplifygen3.types.s3_delivery_config.S3DeliveryConfig"]
    """<p>The Amazon S3 delivery settings.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AccessLogConfig:
    out: AccessLogConfig = {}  # type: ignore[typeddict-item]
    if data.get("CloudWatchLogsConfig") is not None:
        import capo_amplifygen3.types.cloud_watch_logs_delivery_config

        out["cloud_watch_logs_config"] = (
            capo_amplifygen3.types.cloud_watch_logs_delivery_config._deserialize_json(
                data["CloudWatchLogsConfig"]
            )
        )
    if data.get("S3Config") is not None:
        import capo_amplifygen3.types.s3_delivery_config

        out["s3_config"] = capo_amplifygen3.types.s3_delivery_config._deserialize_json(
            data["S3Config"]
        )
    return out
