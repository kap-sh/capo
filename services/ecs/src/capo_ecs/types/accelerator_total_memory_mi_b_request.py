"""Generated from Smithy shape ``com.amazonaws.ecs#AcceleratorTotalMemoryMiBRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.boxed_integer


class AcceleratorTotalMemoryMiBRequest(TypedDict, closed=True):
    min: NotRequired["capo_ecs.types.boxed_integer.BoxedInteger"]
    """<p>The minimum total accelerator memory in MiB. Instance types with less accelerator memory are excluded from selection.</p>"""
    max: NotRequired["capo_ecs.types.boxed_integer.BoxedInteger"]
    """<p>The maximum total accelerator memory in MiB. Instance types with more accelerator memory are excluded from selection.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AcceleratorTotalMemoryMiBRequest) -> dict:
    out: dict = {}
    if "min" in value:
        out["min"] = value["min"]
    if "max" in value:
        out["max"] = value["max"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> AcceleratorTotalMemoryMiBRequest:
    out: AcceleratorTotalMemoryMiBRequest = {}  # type: ignore[typeddict-item]
    if data.get("min") is not None:
        out["min"] = data["min"]
    if data.get("max") is not None:
        out["max"] = data["max"]
    return out
