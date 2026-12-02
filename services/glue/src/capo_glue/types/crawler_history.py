"""Generated from Smithy shape ``com.amazonaws.glue#CrawlerHistory``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.crawl_id
    import capo_glue.types.crawler_history_state
    import capo_glue.types.crawler_history_summary
    import capo_glue.types.description_string
    import capo_glue.types.log_group
    import capo_glue.types.log_stream
    import capo_glue.types.message_prefix
    import capo_glue.types.non_negative_double
    import capo_glue.types.timestamp


class CrawlerHistory(TypedDict, closed=True):
    crawl_id: NotRequired["capo_glue.types.crawl_id.CrawlId"]
    """<p>A UUID identifier for each crawl.</p>"""
    state: NotRequired["capo_glue.types.crawler_history_state.CrawlerHistoryState"]
    """<p>The state of the crawl.</p>"""
    start_time: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>The date and time on which the crawl started.</p>"""
    end_time: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>The date and time on which the crawl ended.</p>"""
    summary: NotRequired[
        "capo_glue.types.crawler_history_summary.CrawlerHistorySummary"
    ]
    """<p>A run summary for the specific crawl in JSON. Contains the catalog tables and partitions that were added, updated, or deleted.</p>"""
    error_message: NotRequired["capo_glue.types.description_string.DescriptionString"]
    """<p>If an error occurred, the error message associated with the crawl.</p>"""
    log_group: NotRequired["capo_glue.types.log_group.LogGroup"]
    """<p>The log group associated with the crawl.</p>"""
    log_stream: NotRequired["capo_glue.types.log_stream.LogStream"]
    """<p>The log stream associated with the crawl.</p>"""
    message_prefix: NotRequired["capo_glue.types.message_prefix.MessagePrefix"]
    """<p>The prefix for a CloudWatch message about this crawl.</p>"""
    dpu_hour: "capo_glue.types.non_negative_double.NonNegativeDouble"
    """<p>The number of data processing units (DPU) used in hours for the crawl.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CrawlerHistory) -> dict:
    out: dict = {}
    if "crawl_id" in value:
        out["CrawlId"] = value["crawl_id"]
    if "state" in value:
        import capo_glue.types.crawler_history_state

        out["State"] = capo_glue.types.crawler_history_state.serialize_aws_json_1_1(
            value["state"]
        )
    if "start_time" in value:
        import capo_glue.types.timestamp

        out["StartTime"] = capo_glue.types.timestamp.serialize_aws_json_1_1(
            value["start_time"]
        )
    if "end_time" in value:
        import capo_glue.types.timestamp

        out["EndTime"] = capo_glue.types.timestamp.serialize_aws_json_1_1(
            value["end_time"]
        )
    if "summary" in value:
        out["Summary"] = value["summary"]
    if "error_message" in value:
        out["ErrorMessage"] = value["error_message"]
    if "log_group" in value:
        out["LogGroup"] = value["log_group"]
    if "log_stream" in value:
        out["LogStream"] = value["log_stream"]
    if "message_prefix" in value:
        out["MessagePrefix"] = value["message_prefix"]
    out["DPUHour"] = (
        "NaN"
        if value.get("dpu_hour", 0) != value.get("dpu_hour", 0)
        else "Infinity"
        if value.get("dpu_hour", 0) == float("inf")
        else "-Infinity"
        if value.get("dpu_hour", 0) == float("-inf")
        else value.get("dpu_hour", 0)
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> CrawlerHistory:
    out: CrawlerHistory = {}  # type: ignore[typeddict-item]
    if data.get("CrawlId") is not None:
        out["crawl_id"] = data["CrawlId"]
    if data.get("State") is not None:
        import capo_glue.types.crawler_history_state

        out["state"] = capo_glue.types.crawler_history_state.deserialize_aws_json_1_1(
            data["State"]
        )
    if data.get("StartTime") is not None:
        import capo_glue.types.timestamp

        out["start_time"] = capo_glue.types.timestamp.deserialize_aws_json_1_1(
            data["StartTime"]
        )
    if data.get("EndTime") is not None:
        import capo_glue.types.timestamp

        out["end_time"] = capo_glue.types.timestamp.deserialize_aws_json_1_1(
            data["EndTime"]
        )
    if data.get("Summary") is not None:
        out["summary"] = data["Summary"]
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    if data.get("LogGroup") is not None:
        out["log_group"] = data["LogGroup"]
    if data.get("LogStream") is not None:
        out["log_stream"] = data["LogStream"]
    if data.get("MessagePrefix") is not None:
        out["message_prefix"] = data["MessagePrefix"]
    if data.get("DPUHour") is not None:
        out["dpu_hour"] = float(data["DPUHour"])
    else:
        out["dpu_hour"] = 0
    return out
