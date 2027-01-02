"""Generated from Smithy shape ``com.amazonaws.neptune#ValidStorageOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.double_range_list
    import capo_neptune.types.range_list
    import capo_neptune.types.string


class ValidStorageOptions(TypedDict, closed=True):
    storage_type: NotRequired["capo_neptune.types.string.String"]
    """<p>Not applicable. In Neptune the storage type is managed at the DB Cluster level.</p>"""
    storage_size: NotRequired["capo_neptune.types.range_list.RangeList"]
    """<p>Not applicable. In Neptune the storage type is managed at the DB Cluster level.</p>"""
    provisioned_iops: NotRequired["capo_neptune.types.range_list.RangeList"]
    """<p>Not applicable. In Neptune the storage type is managed at the DB Cluster level.</p>"""
    iops_to_storage_ratio: NotRequired[
        "capo_neptune.types.double_range_list.DoubleRangeList"
    ]
    """<p>Not applicable. In Neptune the storage type is managed at the DB Cluster level.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ValidStorageOptions:
    out: ValidStorageOptions = {}  # type: ignore[typeddict-item]
    child_storage_type = el.find("StorageType")
    if child_storage_type is not None:
        out["storage_type"] = str(child_storage_type.text or "")
    child_storage_size = el.find("StorageSize")
    if child_storage_size is not None:
        import capo_neptune.types.range_list

        out["storage_size"] = capo_neptune.types.range_list._deserialize_query(
            child_storage_size
        )
    child_provisioned_iops = el.find("ProvisionedIops")
    if child_provisioned_iops is not None:
        import capo_neptune.types.range_list

        out["provisioned_iops"] = capo_neptune.types.range_list._deserialize_query(
            child_provisioned_iops
        )
    child_iops_to_storage_ratio = el.find("IopsToStorageRatio")
    if child_iops_to_storage_ratio is not None:
        import capo_neptune.types.double_range_list

        out["iops_to_storage_ratio"] = (
            capo_neptune.types.double_range_list._deserialize_query(
                child_iops_to_storage_ratio
            )
        )
    return out
