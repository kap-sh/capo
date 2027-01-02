"""Generated from Smithy shape ``com.amazonaws.ec2#VCpuInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.core_count
    import capo_ec2.types.core_count_list
    import capo_ec2.types.threads_per_core
    import capo_ec2.types.threads_per_core_list
    import capo_ec2.types.v_cpu_count


class VCpuInfo(TypedDict, closed=True):
    default_v_cpus: NotRequired["capo_ec2.types.v_cpu_count.VCpuCount"]
    """<p>The default number of vCPUs for the instance type.</p>"""
    default_cores: NotRequired["capo_ec2.types.core_count.CoreCount"]
    """<p>The default number of cores for the instance type.</p>"""
    default_threads_per_core: NotRequired[
        "capo_ec2.types.threads_per_core.ThreadsPerCore"
    ]
    """<p>The default number of threads per core for the instance type.</p>"""
    valid_cores: NotRequired["capo_ec2.types.core_count_list.CoreCountList"]
    """<p>The valid number of cores that can be configured for the instance type.</p>"""
    valid_threads_per_core: NotRequired[
        "capo_ec2.types.threads_per_core_list.ThreadsPerCoreList"
    ]
    """<p>The valid number of threads per core that can be configured for the instance type.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VCpuInfo:
    out: VCpuInfo = {}  # type: ignore[typeddict-item]
    child_default_v_cpus = el.find("defaultVCpus")
    if child_default_v_cpus is not None:
        out["default_v_cpus"] = int(child_default_v_cpus.text or "")
    child_default_cores = el.find("defaultCores")
    if child_default_cores is not None:
        out["default_cores"] = int(child_default_cores.text or "")
    child_default_threads_per_core = el.find("defaultThreadsPerCore")
    if child_default_threads_per_core is not None:
        out["default_threads_per_core"] = int(child_default_threads_per_core.text or "")
    child_valid_cores = el.find("validCores")
    if child_valid_cores is not None:
        import capo_ec2.types.core_count_list

        out["valid_cores"] = capo_ec2.types.core_count_list._deserialize_ec2_query(
            child_valid_cores
        )
    child_valid_threads_per_core = el.find("validThreadsPerCore")
    if child_valid_threads_per_core is not None:
        import capo_ec2.types.threads_per_core_list

        out["valid_threads_per_core"] = (
            capo_ec2.types.threads_per_core_list._deserialize_ec2_query(
                child_valid_threads_per_core
            )
        )
    return out
