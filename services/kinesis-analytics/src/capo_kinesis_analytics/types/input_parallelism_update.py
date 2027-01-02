"""Generated from Smithy shape ``com.amazonaws.kinesisanalytics#InputParallelismUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics.types.input_parallelism_count


class InputParallelismUpdate(TypedDict, closed=True):
    count_update: NotRequired[
        "capo_kinesis_analytics.types.input_parallelism_count.InputParallelismCount"
    ]
    """<p>Number of in-application streams to create for the specified streaming source.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InputParallelismUpdate) -> dict:
    out: dict = {}
    if "count_update" in value:
        out["CountUpdate"] = value["count_update"]
    return out
