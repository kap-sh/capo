"""Generated from Smithy shape ``com.amazonaws.ec2#InferenceDeviceInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.inference_device_count
    import capo_ec2.types.inference_device_manufacturer_name
    import capo_ec2.types.inference_device_memory_info
    import capo_ec2.types.inference_device_name


class InferenceDeviceInfo(TypedDict, closed=True):
    count: NotRequired["capo_ec2.types.inference_device_count.InferenceDeviceCount"]
    """<p>The number of Inference accelerators for the instance type.</p>"""
    name: NotRequired["capo_ec2.types.inference_device_name.InferenceDeviceName"]
    """<p>The name of the Inference accelerator.</p>"""
    manufacturer: NotRequired[
        "capo_ec2.types.inference_device_manufacturer_name.InferenceDeviceManufacturerName"
    ]
    """<p>The manufacturer of the Inference accelerator.</p>"""
    memory_info: NotRequired[
        "capo_ec2.types.inference_device_memory_info.InferenceDeviceMemoryInfo"
    ]
    """<p>Describes the memory available to the inference accelerator.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> InferenceDeviceInfo:
    out: InferenceDeviceInfo = {}  # type: ignore[typeddict-item]
    child_count = el.find("count")
    if child_count is not None:
        out["count"] = int(child_count.text or "")
    child_name = el.find("name")
    if child_name is not None:
        out["name"] = str(child_name.text or "")
    child_manufacturer = el.find("manufacturer")
    if child_manufacturer is not None:
        out["manufacturer"] = str(child_manufacturer.text or "")
    child_memory_info = el.find("memoryInfo")
    if child_memory_info is not None:
        import capo_ec2.types.inference_device_memory_info

        out["memory_info"] = (
            capo_ec2.types.inference_device_memory_info._deserialize_ec2_query(
                child_memory_info
            )
        )
    return out
