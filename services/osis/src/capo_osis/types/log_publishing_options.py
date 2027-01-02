"""Generated from Smithy shape ``com.amazonaws.osis#LogPublishingOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_osis.types.boolean
    import capo_osis.types.cloud_watch_log_destination


class LogPublishingOptions(TypedDict, closed=True):
    is_logging_enabled: NotRequired["capo_osis.types.boolean.Boolean"]
    """<p>Whether logs should be published.</p>"""
    cloud_watch_log_destination: NotRequired[
        "capo_osis.types.cloud_watch_log_destination.CloudWatchLogDestination"
    ]
    """<p>The destination for OpenSearch Ingestion logs sent to Amazon CloudWatch Logs. This parameter is required if <code>IsLoggingEnabled</code> is set to <code>true</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LogPublishingOptions) -> dict:
    out: dict = {}
    if "is_logging_enabled" in value:
        out["IsLoggingEnabled"] = value["is_logging_enabled"]
    if "cloud_watch_log_destination" in value:
        import capo_osis.types.cloud_watch_log_destination

        out["CloudWatchLogDestination"] = (
            capo_osis.types.cloud_watch_log_destination._serialize_json(
                value["cloud_watch_log_destination"]
            )
        )
    return out


def _deserialize_json(data: dict) -> LogPublishingOptions:
    out: LogPublishingOptions = {}  # type: ignore[typeddict-item]
    if data.get("IsLoggingEnabled") is not None:
        out["is_logging_enabled"] = data["IsLoggingEnabled"]
    if data.get("CloudWatchLogDestination") is not None:
        import capo_osis.types.cloud_watch_log_destination

        out["cloud_watch_log_destination"] = (
            capo_osis.types.cloud_watch_log_destination._deserialize_json(
                data["CloudWatchLogDestination"]
            )
        )
    return out
