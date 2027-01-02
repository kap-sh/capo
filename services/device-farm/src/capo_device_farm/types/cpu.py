"""Generated from Smithy shape ``com.amazonaws.devicefarm#CPU``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.double
    import capo_device_farm.types.string


class CPU(TypedDict, closed=True):
    frequency: NotRequired["capo_device_farm.types.string.String"]
    """<p>The CPU's frequency.</p>"""
    architecture: NotRequired["capo_device_farm.types.string.String"]
    """<p>The CPU's architecture (for example, x86 or ARM).</p>"""
    clock: NotRequired["capo_device_farm.types.double.Double"]
    """<p>The clock speed of the device's CPU, expressed in hertz (Hz). For example, a 1.2 GHz CPU is expressed as 1200000000.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CPU:
    out: CPU = {}  # type: ignore[typeddict-item]
    if data.get("frequency") is not None:
        out["frequency"] = data["frequency"]
    if data.get("architecture") is not None:
        out["architecture"] = data["architecture"]
    if data.get("clock") is not None:
        out["clock"] = float(data["clock"])
    return out
