"""Generated from Smithy shape ``com.amazonaws.ec2#NeuronDeviceCoreInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.neuron_device_core_count
    import capo_ec2.types.neuron_device_core_version


class NeuronDeviceCoreInfo(TypedDict, closed=True):
    count: NotRequired["capo_ec2.types.neuron_device_core_count.NeuronDeviceCoreCount"]
    """<p>The number of cores available to the neuron accelerator.</p>"""
    version: NotRequired[
        "capo_ec2.types.neuron_device_core_version.NeuronDeviceCoreVersion"
    ]
    """<p>The version of the neuron accelerator.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> NeuronDeviceCoreInfo:
    out: NeuronDeviceCoreInfo = {}  # type: ignore[typeddict-item]
    child_count = el.find("count")
    if child_count is not None:
        out["count"] = int(child_count.text or "")
    child_version = el.find("version")
    if child_version is not None:
        out["version"] = int(child_version.text or "")
    return out
