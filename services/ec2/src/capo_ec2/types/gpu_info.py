"""Generated from Smithy shape ``com.amazonaws.ec2#GpuInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.gpu_device_info_list
    import capo_ec2.types.total_gpu_memory


class GpuInfo(TypedDict, closed=True):
    gpus: NotRequired["capo_ec2.types.gpu_device_info_list.GpuDeviceInfoList"]
    """<p>Describes the GPU accelerators for the instance type.</p>"""
    total_gpu_memory_in_mi_b: NotRequired[
        "capo_ec2.types.total_gpu_memory.totalGpuMemory"
    ]
    """<p>The total size of the memory for the GPU accelerators for the instance type, in MiB.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> GpuInfo:
    out: GpuInfo = {}  # type: ignore[typeddict-item]
    child_gpus = el.find("gpus")
    if child_gpus is not None:
        import capo_ec2.types.gpu_device_info_list

        out["gpus"] = capo_ec2.types.gpu_device_info_list._deserialize_ec2_query(
            child_gpus
        )
    child_total_gpu_memory_in_mi_b = el.find("totalGpuMemoryInMiB")
    if child_total_gpu_memory_in_mi_b is not None:
        out["total_gpu_memory_in_mi_b"] = int(child_total_gpu_memory_in_mi_b.text or "")
    return out
