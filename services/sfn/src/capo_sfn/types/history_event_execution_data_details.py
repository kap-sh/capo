"""Generated from Smithy shape ``com.amazonaws.sfn#HistoryEventExecutionDataDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sfn.types.truncated


class HistoryEventExecutionDataDetails(TypedDict, closed=True):
    truncated: "capo_sfn.types.truncated.truncated"
    """<p>Indicates whether input or output was truncated in the response. Always <code>false</code> for API calls. In CloudWatch logs, the value will be true if the data is truncated due to size limits.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> HistoryEventExecutionDataDetails:
    out: HistoryEventExecutionDataDetails = {}  # type: ignore[typeddict-item]
    if data.get("truncated") is not None:
        out["truncated"] = data["truncated"]
    else:
        out["truncated"] = False
    return out
