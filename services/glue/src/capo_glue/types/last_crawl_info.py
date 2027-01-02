"""Generated from Smithy shape ``com.amazonaws.glue#LastCrawlInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.description_string
    import capo_glue.types.last_crawl_status
    import capo_glue.types.log_group
    import capo_glue.types.log_stream
    import capo_glue.types.message_prefix
    import capo_glue.types.timestamp


class LastCrawlInfo(TypedDict, closed=True):
    status: NotRequired["capo_glue.types.last_crawl_status.LastCrawlStatus"]
    """<p>Status of the last crawl.</p>"""
    error_message: NotRequired["capo_glue.types.description_string.DescriptionString"]
    """<p>If an error occurred, the error information about the last crawl.</p>"""
    log_group: NotRequired["capo_glue.types.log_group.LogGroup"]
    """<p>The log group for the last crawl.</p>"""
    log_stream: NotRequired["capo_glue.types.log_stream.LogStream"]
    """<p>The log stream for the last crawl.</p>"""
    message_prefix: NotRequired["capo_glue.types.message_prefix.MessagePrefix"]
    """<p>The prefix for a message about this crawl.</p>"""
    start_time: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>The time at which the crawl started.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LastCrawlInfo:
    out: LastCrawlInfo = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_glue.types.last_crawl_status

        out["status"] = capo_glue.types.last_crawl_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    if data.get("LogGroup") is not None:
        out["log_group"] = data["LogGroup"]
    if data.get("LogStream") is not None:
        out["log_stream"] = data["LogStream"]
    if data.get("MessagePrefix") is not None:
        out["message_prefix"] = data["MessagePrefix"]
    if data.get("StartTime") is not None:
        import capo_glue.types.timestamp

        out["start_time"] = capo_glue.types.timestamp._deserialize_aws_json_1_1(
            data["StartTime"]
        )
    return out
