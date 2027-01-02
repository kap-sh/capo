"""Generated from Smithy shape ``com.amazonaws.ec2#MemoryInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.memory_size


class MemoryInfo(TypedDict, closed=True):
    size_in_mi_b: NotRequired["capo_ec2.types.memory_size.MemorySize"]
    """<p>The size of the memory, in MiB.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> MemoryInfo:
    out: MemoryInfo = {}  # type: ignore[typeddict-item]
    child_size_in_mi_b = el.find("sizeInMiB")
    if child_size_in_mi_b is not None:
        out["size_in_mi_b"] = int(child_size_in_mi_b.text or "")
    return out
