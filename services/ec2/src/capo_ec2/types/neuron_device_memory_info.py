"""Generated from Smithy shape ``com.amazonaws.ec2#NeuronDeviceMemoryInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.neuron_device_memory_size


class NeuronDeviceMemoryInfo(TypedDict, closed=True):
    size_in_mi_b: NotRequired[
        "capo_ec2.types.neuron_device_memory_size.NeuronDeviceMemorySize"
    ]
    """<p>The size of the memory available to the neuron accelerator, in MiB.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> NeuronDeviceMemoryInfo:
    out: NeuronDeviceMemoryInfo = {}  # type: ignore[typeddict-item]
    child_size_in_mi_b = el.find("sizeInMiB")
    if child_size_in_mi_b is not None:
        out["size_in_mi_b"] = int(child_size_in_mi_b.text or "")
    return out
