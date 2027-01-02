"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#ParseRoute53``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.source


class ParseRoute53(TypedDict, closed=True):
    source: NotRequired["capo_cloudwatch_logs.types.source.Source"]
    """<p>Omit this parameter and the whole log message will be processed by this processor. No other value than <code>@message</code> is allowed for <code>source</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ParseRoute53) -> dict:
    out: dict = {}
    if "source" in value:
        out["source"] = value["source"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> ParseRoute53:
    out: ParseRoute53 = {}  # type: ignore[typeddict-item]
    if data.get("source") is not None:
        out["source"] = data["source"]
    return out
