"""Generated from Smithy shape ``com.amazonaws.ec2#AcceleratorTotalMemoryMiB``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.integer


class AcceleratorTotalMemoryMiB(TypedDict, closed=True):
    min: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The minimum amount of accelerator memory, in MiB. If this parameter is not specified, there is no minimum limit.</p>"""
    max: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The maximum amount of accelerator memory, in MiB. If this parameter is not specified, there is no maximum limit.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: AcceleratorTotalMemoryMiB, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "min" in value:
        pairs.append((f"{key_prefix}Min", str(value["min"])))
    if "max" in value:
        pairs.append((f"{key_prefix}Max", str(value["max"])))


def _deserialize_ec2_query(el: Element) -> AcceleratorTotalMemoryMiB:
    out: AcceleratorTotalMemoryMiB = {}  # type: ignore[typeddict-item]
    child_min = el.find("min")
    if child_min is not None:
        out["min"] = int(child_min.text or "")
    child_max = el.find("max")
    if child_max is not None:
        out["max"] = int(child_max.text or "")
    return out
