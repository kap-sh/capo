"""Generated from Smithy shape ``com.amazonaws.kinesis#WarmThroughputObject``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis.types.natural_integer_object


class WarmThroughputObject(TypedDict, closed=True):
    target_mi_bps: NotRequired[
        "capo_kinesis.types.natural_integer_object.NaturalIntegerObject"
    ]
    """<p>The target warm throughput value on the stream. This indicates that the stream is currently scaling towards this target value.</p>"""
    current_mi_bps: NotRequired[
        "capo_kinesis.types.natural_integer_object.NaturalIntegerObject"
    ]
    """<p>The current warm throughput value on the stream. This is the write throughput in MiBps that the stream is currently scaled to handle.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> WarmThroughputObject:
    out: WarmThroughputObject = {}  # type: ignore[typeddict-item]
    if data.get("TargetMiBps") is not None:
        out["target_mi_bps"] = data["TargetMiBps"]
    if data.get("CurrentMiBps") is not None:
        out["current_mi_bps"] = data["CurrentMiBps"]
    return out
