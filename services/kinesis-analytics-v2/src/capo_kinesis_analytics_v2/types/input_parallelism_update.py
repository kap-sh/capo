"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#InputParallelismUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.input_parallelism_count


class InputParallelismUpdate(TypedDict, closed=True):
    count_update: (
        "capo_kinesis_analytics_v2.types.input_parallelism_count.InputParallelismCount"
    )
    """<p>The number of in-application streams to create for the specified streaming source.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InputParallelismUpdate) -> dict:
    out: dict = {}
    out["CountUpdate"] = value["count_update"]
    return out
