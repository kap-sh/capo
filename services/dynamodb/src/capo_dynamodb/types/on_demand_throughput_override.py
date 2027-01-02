"""Generated from Smithy shape ``com.amazonaws.dynamodb#OnDemandThroughputOverride``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.long_object


class OnDemandThroughputOverride(TypedDict, closed=True):
    max_read_request_units: NotRequired["capo_dynamodb.types.long_object.LongObject"]
    """<p>Maximum number of read request units for the specified replica table.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: OnDemandThroughputOverride) -> dict:
    out: dict = {}
    if "max_read_request_units" in value:
        out["MaxReadRequestUnits"] = value["max_read_request_units"]
    return out


def _deserialize_aws_json_1_0(data: dict) -> OnDemandThroughputOverride:
    out: OnDemandThroughputOverride = {}  # type: ignore[typeddict-item]
    if data.get("MaxReadRequestUnits") is not None:
        out["max_read_request_units"] = data["MaxReadRequestUnits"]
    return out
