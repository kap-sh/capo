"""Generated from Smithy shape ``com.amazonaws.ec2#InferenceAcceleratorInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.inference_device_info_list
    import capo_ec2.types.total_inference_memory


class InferenceAcceleratorInfo(TypedDict, closed=True):
    accelerators: NotRequired[
        "capo_ec2.types.inference_device_info_list.InferenceDeviceInfoList"
    ]
    """<p>Describes the Inference accelerators for the instance type.</p>"""
    total_inference_memory_in_mi_b: NotRequired[
        "capo_ec2.types.total_inference_memory.totalInferenceMemory"
    ]
    """<p>The total size of the memory for the inference accelerators for the instance type, in MiB.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> InferenceAcceleratorInfo:
    out: InferenceAcceleratorInfo = {}  # type: ignore[typeddict-item]
    child_accelerators = el.find("accelerators")
    if child_accelerators is not None:
        import capo_ec2.types.inference_device_info_list

        out["accelerators"] = (
            capo_ec2.types.inference_device_info_list._deserialize_ec2_query(
                child_accelerators
            )
        )
    child_total_inference_memory_in_mi_b = el.find("totalInferenceMemoryInMiB")
    if child_total_inference_memory_in_mi_b is not None:
        out["total_inference_memory_in_mi_b"] = int(
            child_total_inference_memory_in_mi_b.text or ""
        )
    return out
