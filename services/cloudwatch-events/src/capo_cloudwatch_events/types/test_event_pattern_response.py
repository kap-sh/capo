"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#TestEventPatternResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.boolean


class TestEventPatternResponse(TypedDict, closed=True):
    result: "capo_cloudwatch_events.types.boolean.Boolean"
    """<p>Indicates whether the event matches the event pattern.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TestEventPatternResponse:
    out: TestEventPatternResponse = {}  # type: ignore[typeddict-item]
    if data.get("Result") is not None:
        out["result"] = data["Result"]
    else:
        out["result"] = False
    return out
