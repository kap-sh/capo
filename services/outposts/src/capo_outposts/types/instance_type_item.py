"""Generated from Smithy shape ``com.amazonaws.outposts#InstanceTypeItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.instance_type
    import capo_outposts.types.vcpu_count


class InstanceTypeItem(TypedDict, closed=True):
    instance_type: NotRequired["capo_outposts.types.instance_type.InstanceType"]
    vcp_us: NotRequired["capo_outposts.types.vcpu_count.VCPUCount"]
    """<p>The number of default VCPUs in an instance type.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InstanceTypeItem:
    out: InstanceTypeItem = {}  # type: ignore[typeddict-item]
    if data.get("InstanceType") is not None:
        out["instance_type"] = data["InstanceType"]
    if data.get("VCPUs") is not None:
        out["vcp_us"] = data["VCPUs"]
    return out
