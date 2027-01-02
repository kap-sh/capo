"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#FieldsData``."""

import json
from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudwatch_logs._protocol.eventstream import Message

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.data


class FieldsData(TypedDict, closed=True):
    data: NotRequired["capo_cloudwatch_logs.types.data.Data"]
    """<p>The actual log data content returned in the streaming response. This contains the fields and values of the log event in a structured format that can be parsed and processed by the client.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> FieldsData:
    out: FieldsData = {}  # type: ignore[typeddict-item]
    if data.get("data") is not None:
        import capo_cloudwatch_logs.types.data

        out["data"] = capo_cloudwatch_logs.types.data._deserialize_aws_json_1_1(
            data["data"]
        )
    return out


def _deserialize_event_aws_json_1_1(message: Message) -> FieldsData:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: FieldsData = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_aws_json_1_1(json.loads(payload))
    return out
