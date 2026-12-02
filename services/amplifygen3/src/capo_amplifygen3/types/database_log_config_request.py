"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DatabaseLogConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.database_cloud_watch_logs_delivery_config_request
    import capo_amplifygen3.types.database_s3_delivery_config_request


class DatabaseLogConfigRequest(TypedDict, closed=True):
    cloud_watch_logs_config: NotRequired[
        "capo_amplifygen3.types.database_cloud_watch_logs_delivery_config_request.DatabaseCloudWatchLogsDeliveryConfigRequest"
    ]
    """<p>The Amazon CloudWatch Logs delivery settings.</p>"""
    s3_config: NotRequired[
        "capo_amplifygen3.types.database_s3_delivery_config_request.DatabaseS3DeliveryConfigRequest"
    ]
    """<p>The Amazon S3 delivery settings.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DatabaseLogConfigRequest) -> dict:
    out: dict = {}
    if "cloud_watch_logs_config" in value:
        import capo_amplifygen3.types.database_cloud_watch_logs_delivery_config_request

        out["CloudWatchLogsConfig"] = (
            capo_amplifygen3.types.database_cloud_watch_logs_delivery_config_request.serialize_json(
                value["cloud_watch_logs_config"]
            )
        )
    if "s3_config" in value:
        import capo_amplifygen3.types.database_s3_delivery_config_request

        out["S3Config"] = (
            capo_amplifygen3.types.database_s3_delivery_config_request.serialize_json(
                value["s3_config"]
            )
        )
    return out


def deserialize_json(data: dict) -> DatabaseLogConfigRequest:
    out: DatabaseLogConfigRequest = {}  # type: ignore[typeddict-item]
    if data.get("CloudWatchLogsConfig") is not None:
        import capo_amplifygen3.types.database_cloud_watch_logs_delivery_config_request

        out["cloud_watch_logs_config"] = (
            capo_amplifygen3.types.database_cloud_watch_logs_delivery_config_request.deserialize_json(
                data["CloudWatchLogsConfig"]
            )
        )
    if data.get("S3Config") is not None:
        import capo_amplifygen3.types.database_s3_delivery_config_request

        out["s3_config"] = (
            capo_amplifygen3.types.database_s3_delivery_config_request.deserialize_json(
                data["S3Config"]
            )
        )
    return out
