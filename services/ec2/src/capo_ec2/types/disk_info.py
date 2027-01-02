"""Generated from Smithy shape ``com.amazonaws.ec2#DiskInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.disk_count
    import capo_ec2.types.disk_size
    import capo_ec2.types.disk_type


class DiskInfo(TypedDict, closed=True):
    size_in_gb: NotRequired["capo_ec2.types.disk_size.DiskSize"]
    """<p>The size of the disk in GB.</p>"""
    count: NotRequired["capo_ec2.types.disk_count.DiskCount"]
    """<p>The number of disks with this configuration.</p>"""
    type: NotRequired["capo_ec2.types.disk_type.DiskType"]
    """<p>The type of disk.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DiskInfo:
    out: DiskInfo = {}  # type: ignore[typeddict-item]
    child_size_in_gb = el.find("sizeInGB")
    if child_size_in_gb is not None:
        out["size_in_gb"] = int(child_size_in_gb.text or "")
    child_count = el.find("count")
    if child_count is not None:
        out["count"] = int(child_count.text or "")
    child_type = el.find("type")
    if child_type is not None:
        import capo_ec2.types.disk_type

        out["type"] = capo_ec2.types.disk_type._deserialize_ec2_query(child_type)
    return out
