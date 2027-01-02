"""Generated from Smithy shape ``com.amazonaws.glue#Crawl``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.crawl_state
    import capo_glue.types.description_string
    import capo_glue.types.log_group
    import capo_glue.types.log_stream
    import capo_glue.types.timestamp_value


class Crawl(TypedDict, closed=True):
    state: NotRequired["capo_glue.types.crawl_state.CrawlState"]
    """<p>The state of the crawler.</p>"""
    started_on: NotRequired["capo_glue.types.timestamp_value.TimestampValue"]
    """<p>The date and time on which the crawl started.</p>"""
    completed_on: NotRequired["capo_glue.types.timestamp_value.TimestampValue"]
    """<p>The date and time on which the crawl completed.</p>"""
    error_message: NotRequired["capo_glue.types.description_string.DescriptionString"]
    """<p>The error message associated with the crawl.</p>"""
    log_group: NotRequired["capo_glue.types.log_group.LogGroup"]
    """<p>The log group associated with the crawl.</p>"""
    log_stream: NotRequired["capo_glue.types.log_stream.LogStream"]
    """<p>The log stream associated with the crawl.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Crawl:
    out: Crawl = {}  # type: ignore[typeddict-item]
    if data.get("State") is not None:
        import capo_glue.types.crawl_state

        out["state"] = capo_glue.types.crawl_state._deserialize_aws_json_1_1(
            data["State"]
        )
    if data.get("StartedOn") is not None:
        import capo_glue.types.timestamp_value

        out["started_on"] = capo_glue.types.timestamp_value._deserialize_aws_json_1_1(
            data["StartedOn"]
        )
    if data.get("CompletedOn") is not None:
        import capo_glue.types.timestamp_value

        out["completed_on"] = capo_glue.types.timestamp_value._deserialize_aws_json_1_1(
            data["CompletedOn"]
        )
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    if data.get("LogGroup") is not None:
        out["log_group"] = data["LogGroup"]
    if data.get("LogStream") is not None:
        out["log_stream"] = data["LogStream"]
    return out
