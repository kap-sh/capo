"""Generated from Smithy shape ``com.amazonaws.amplifygen3#WafLogConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.waf_cloud_watch_logs_delivery_config
    import capo_amplifygen3.types.waf_s3_delivery_config


class WafLogConfig(TypedDict, closed=True):
    cloud_watch_logs_config: NotRequired[
        "capo_amplifygen3.types.waf_cloud_watch_logs_delivery_config.WafCloudWatchLogsDeliveryConfig"
    ]
    """<p>The Amazon CloudWatch Logs delivery settings.</p>"""
    s3_config: NotRequired[
        "capo_amplifygen3.types.waf_s3_delivery_config.WafS3DeliveryConfig"
    ]
    """<p>The Amazon S3 delivery settings.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: WafLogConfig) -> dict:
    out: dict = {}
    if "cloud_watch_logs_config" in value:
        import capo_amplifygen3.types.waf_cloud_watch_logs_delivery_config

        out["CloudWatchLogsConfig"] = (
            capo_amplifygen3.types.waf_cloud_watch_logs_delivery_config.serialize_json(
                value["cloud_watch_logs_config"]
            )
        )
    if "s3_config" in value:
        import capo_amplifygen3.types.waf_s3_delivery_config

        out["S3Config"] = capo_amplifygen3.types.waf_s3_delivery_config.serialize_json(
            value["s3_config"]
        )
    return out


def deserialize_json(data: dict) -> WafLogConfig:
    out: WafLogConfig = {}  # type: ignore[typeddict-item]
    if data.get("CloudWatchLogsConfig") is not None:
        import capo_amplifygen3.types.waf_cloud_watch_logs_delivery_config

        out["cloud_watch_logs_config"] = (
            capo_amplifygen3.types.waf_cloud_watch_logs_delivery_config.deserialize_json(
                data["CloudWatchLogsConfig"]
            )
        )
    if data.get("S3Config") is not None:
        import capo_amplifygen3.types.waf_s3_delivery_config

        out["s3_config"] = (
            capo_amplifygen3.types.waf_s3_delivery_config.deserialize_json(
                data["S3Config"]
            )
        )
    return out
