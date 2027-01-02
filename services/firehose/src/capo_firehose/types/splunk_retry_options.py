"""Generated from Smithy shape ``com.amazonaws.firehose#SplunkRetryOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_firehose.types.splunk_retry_duration_in_seconds


class SplunkRetryOptions(TypedDict, closed=True):
    duration_in_seconds: NotRequired[
        "capo_firehose.types.splunk_retry_duration_in_seconds.SplunkRetryDurationInSeconds"
    ]
    """<p>The total amount of time that Firehose spends on retries. This duration starts after the initial attempt to send data to Splunk fails. It doesn't include the periods during which Firehose waits for acknowledgment from Splunk after each attempt.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SplunkRetryOptions) -> dict:
    out: dict = {}
    if "duration_in_seconds" in value:
        out["DurationInSeconds"] = value["duration_in_seconds"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> SplunkRetryOptions:
    out: SplunkRetryOptions = {}  # type: ignore[typeddict-item]
    if data.get("DurationInSeconds") is not None:
        out["duration_in_seconds"] = data["DurationInSeconds"]
    return out
