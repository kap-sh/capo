"""Generated from Smithy shape ``com.amazonaws.redshift#CustomerStorageMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.double


class CustomerStorageMessage(TypedDict, closed=True):
    total_backup_size_in_mega_bytes: NotRequired["capo_redshift.types.double.Double"]
    """<p>The total amount of storage currently used for snapshots.</p>"""
    total_provisioned_storage_in_mega_bytes: NotRequired[
        "capo_redshift.types.double.Double"
    ]
    """<p>The total amount of storage currently provisioned.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CustomerStorageMessage:
    out: CustomerStorageMessage = {}  # type: ignore[typeddict-item]
    child_total_backup_size_in_mega_bytes = el.find("TotalBackupSizeInMegaBytes")
    if child_total_backup_size_in_mega_bytes is not None:
        out["total_backup_size_in_mega_bytes"] = float(
            child_total_backup_size_in_mega_bytes.text or ""
        )
    child_total_provisioned_storage_in_mega_bytes = el.find(
        "TotalProvisionedStorageInMegaBytes"
    )
    if child_total_provisioned_storage_in_mega_bytes is not None:
        out["total_provisioned_storage_in_mega_bytes"] = float(
            child_total_provisioned_storage_in_mega_bytes.text or ""
        )
    return out
