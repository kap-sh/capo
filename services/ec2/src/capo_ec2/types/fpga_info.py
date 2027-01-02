"""Generated from Smithy shape ``com.amazonaws.ec2#FpgaInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.fpga_device_info_list
    import capo_ec2.types.total_fpga_memory


class FpgaInfo(TypedDict, closed=True):
    fpgas: NotRequired["capo_ec2.types.fpga_device_info_list.FpgaDeviceInfoList"]
    """<p>Describes the FPGAs for the instance type.</p>"""
    total_fpga_memory_in_mi_b: NotRequired[
        "capo_ec2.types.total_fpga_memory.totalFpgaMemory"
    ]
    """<p>The total memory of all FPGA accelerators for the instance type.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> FpgaInfo:
    out: FpgaInfo = {}  # type: ignore[typeddict-item]
    child_fpgas = el.find("fpgas")
    if child_fpgas is not None:
        import capo_ec2.types.fpga_device_info_list

        out["fpgas"] = capo_ec2.types.fpga_device_info_list._deserialize_ec2_query(
            child_fpgas
        )
    child_total_fpga_memory_in_mi_b = el.find("totalFpgaMemoryInMiB")
    if child_total_fpga_memory_in_mi_b is not None:
        out["total_fpga_memory_in_mi_b"] = int(
            child_total_fpga_memory_in_mi_b.text or ""
        )
    return out
