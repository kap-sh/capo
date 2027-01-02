"""Generated from Smithy shape ``com.amazonaws.rds#AvailableAdditionalStorageVolumesOptionList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.available_additional_storage_volumes_option

AvailableAdditionalStorageVolumesOptionList: TypeAlias = list[
    "capo_rds.types.available_additional_storage_volumes_option.AvailableAdditionalStorageVolumesOption"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> AvailableAdditionalStorageVolumesOptionList:
    import capo_rds.types.available_additional_storage_volumes_option

    out: AvailableAdditionalStorageVolumesOptionList = []
    for child in el.findall("AvailableAdditionalStorageVolumesOption"):
        out.append(
            capo_rds.types.available_additional_storage_volumes_option._deserialize_query(
                child
            )
        )
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> AvailableAdditionalStorageVolumesOptionList:
    import capo_rds.types.available_additional_storage_volumes_option

    out: AvailableAdditionalStorageVolumesOptionList = []
    for child in parent.findall(tag):
        out.append(
            capo_rds.types.available_additional_storage_volumes_option._deserialize_query(
                child
            )
        )
    return out
