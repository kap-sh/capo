"""Generated from Smithy shape ``com.amazonaws.rds#AdditionalStorageVolumesOutputList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.additional_storage_volume_output

AdditionalStorageVolumesOutputList: TypeAlias = list[
    "capo_rds.types.additional_storage_volume_output.AdditionalStorageVolumeOutput"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> AdditionalStorageVolumesOutputList:
    import capo_rds.types.additional_storage_volume_output

    out: AdditionalStorageVolumesOutputList = []
    for child in el.findall("member"):
        out.append(
            capo_rds.types.additional_storage_volume_output._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> AdditionalStorageVolumesOutputList:
    import capo_rds.types.additional_storage_volume_output

    out: AdditionalStorageVolumesOutputList = []
    for child in parent.findall(tag):
        out.append(
            capo_rds.types.additional_storage_volume_output._deserialize_query(child)
        )
    return out
