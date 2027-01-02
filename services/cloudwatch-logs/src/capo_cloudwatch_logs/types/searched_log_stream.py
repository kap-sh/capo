"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#SearchedLogStream``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.log_stream_name
    import capo_cloudwatch_logs.types.log_stream_searched_completely


class SearchedLogStream(TypedDict, closed=True):
    log_stream_name: NotRequired[
        "capo_cloudwatch_logs.types.log_stream_name.LogStreamName"
    ]
    """<p>The name of the log stream.</p>"""
    searched_completely: NotRequired[
        "capo_cloudwatch_logs.types.log_stream_searched_completely.LogStreamSearchedCompletely"
    ]
    """<p>Indicates whether all the events in this log stream were searched.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SearchedLogStream:
    out: SearchedLogStream = {}  # type: ignore[typeddict-item]
    if data.get("logStreamName") is not None:
        out["log_stream_name"] = data["logStreamName"]
    if data.get("searchedCompletely") is not None:
        out["searched_completely"] = data["searchedCompletely"]
    return out
