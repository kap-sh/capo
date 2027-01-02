"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceStorageInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.disk_info_list
    import capo_ec2.types.disk_size
    import capo_ec2.types.ephemeral_nvme_support
    import capo_ec2.types.instance_storage_encryption_support


class InstanceStorageInfo(TypedDict, closed=True):
    total_size_in_gb: NotRequired["capo_ec2.types.disk_size.DiskSize"]
    """<p>The total size of the disks, in GB.</p>"""
    disks: NotRequired["capo_ec2.types.disk_info_list.DiskInfoList"]
    """<p>Describes the disks that are available for the instance type.</p>"""
    nvme_support: NotRequired[
        "capo_ec2.types.ephemeral_nvme_support.EphemeralNvmeSupport"
    ]
    """<p>Indicates whether non-volatile memory express (NVMe) is supported.</p>"""
    encryption_support: NotRequired[
        "capo_ec2.types.instance_storage_encryption_support.InstanceStorageEncryptionSupport"
    ]
    """<p>Indicates whether data is encrypted at rest.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> InstanceStorageInfo:
    out: InstanceStorageInfo = {}  # type: ignore[typeddict-item]
    child_total_size_in_gb = el.find("totalSizeInGB")
    if child_total_size_in_gb is not None:
        out["total_size_in_gb"] = int(child_total_size_in_gb.text or "")
    child_disks = el.find("disks")
    if child_disks is not None:
        import capo_ec2.types.disk_info_list

        out["disks"] = capo_ec2.types.disk_info_list._deserialize_ec2_query(child_disks)
    child_nvme_support = el.find("nvmeSupport")
    if child_nvme_support is not None:
        import capo_ec2.types.ephemeral_nvme_support

        out["nvme_support"] = (
            capo_ec2.types.ephemeral_nvme_support._deserialize_ec2_query(
                child_nvme_support
            )
        )
    child_encryption_support = el.find("encryptionSupport")
    if child_encryption_support is not None:
        import capo_ec2.types.instance_storage_encryption_support

        out["encryption_support"] = (
            capo_ec2.types.instance_storage_encryption_support._deserialize_ec2_query(
                child_encryption_support
            )
        )
    return out
