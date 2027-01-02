"""Generated from Smithy shape ``com.amazonaws.lightsail#InstanceHardware``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.disk_list
    import capo_lightsail.types.float
    import capo_lightsail.types.integer


class InstanceHardware(TypedDict, closed=True):
    cpu_count: NotRequired["capo_lightsail.types.integer.integer"]
    """<p>The number of vCPUs the instance has.</p>"""
    disks: NotRequired["capo_lightsail.types.disk_list.DiskList"]
    """<p>The disks attached to the instance.</p>"""
    ram_size_in_gb: NotRequired["capo_lightsail.types.float.float"]
    """<p>The amount of RAM in GB on the instance (<code>1.0</code>).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InstanceHardware:
    out: InstanceHardware = {}  # type: ignore[typeddict-item]
    if data.get("cpuCount") is not None:
        out["cpu_count"] = data["cpuCount"]
    if data.get("disks") is not None:
        import capo_lightsail.types.disk_list

        out["disks"] = capo_lightsail.types.disk_list._deserialize_aws_json_1_1(
            data["disks"]
        )
    if data.get("ramSizeInGb") is not None:
        out["ram_size_in_gb"] = float(data["ramSizeInGb"])
    return out
