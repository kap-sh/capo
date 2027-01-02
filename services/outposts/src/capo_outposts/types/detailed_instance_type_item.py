"""Generated from Smithy shape ``com.amazonaws.outposts#DetailedInstanceTypeItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.form_factor_config_list
    import capo_outposts.types.instance_type
    import capo_outposts.types.memory_in_mib
    import capo_outposts.types.network_performance
    import capo_outposts.types.vcpu_count


class DetailedInstanceTypeItem(TypedDict, closed=True):
    instance_type: NotRequired["capo_outposts.types.instance_type.InstanceType"]
    """<p>The instance type.</p>"""
    vcp_us: NotRequired["capo_outposts.types.vcpu_count.VCPUCount"]
    """<p>The number of default VCPUs in the instance type.</p>"""
    memory_in_mib: "capo_outposts.types.memory_in_mib.MemoryInMib"
    """<p>The memory size of the instance type, in MiB.</p>"""
    network_performance: NotRequired[
        "capo_outposts.types.network_performance.NetworkPerformance"
    ]
    """<p>The network performance of the instance type.</p>"""
    form_factor_configs: NotRequired[
        "capo_outposts.types.form_factor_config_list.FormFactorConfigList"
    ]
    """<p>The supported form factor and Outpost generation configurations for the instance type.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DetailedInstanceTypeItem:
    out: DetailedInstanceTypeItem = {}  # type: ignore[typeddict-item]
    if data.get("InstanceType") is not None:
        out["instance_type"] = data["InstanceType"]
    if data.get("VCPUs") is not None:
        out["vcp_us"] = data["VCPUs"]
    if data.get("MemoryInMib") is not None:
        out["memory_in_mib"] = data["MemoryInMib"]
    else:
        out["memory_in_mib"] = 0
    if data.get("NetworkPerformance") is not None:
        out["network_performance"] = data["NetworkPerformance"]
    if data.get("FormFactorConfigs") is not None:
        import capo_outposts.types.form_factor_config_list

        out["form_factor_configs"] = (
            capo_outposts.types.form_factor_config_list._deserialize_json(
                data["FormFactorConfigs"]
            )
        )
    return out
