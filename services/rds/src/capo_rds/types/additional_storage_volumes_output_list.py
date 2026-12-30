"""Generated from Smithy shape ``com.amazonaws.rds#AdditionalStorageVolumesOutputList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.additional_storage_volume_output

AdditionalStorageVolumesOutputList: TypeAlias = list[
    "capo_rds.types.additional_storage_volume_output.AdditionalStorageVolumeOutput"
]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> AdditionalStorageVolumesOutputList:
    import capo_rds.types.additional_storage_volume_output

    out: AdditionalStorageVolumesOutputList = []
    for child in el.findall("member"):
        out.append(
            capo_rds.types.additional_storage_volume_output.deserialize_query(child)
        )
    return out


def deserialize_query_flat(
    parent: Element, tag: str
) -> AdditionalStorageVolumesOutputList:
    import capo_rds.types.additional_storage_volume_output

    out: AdditionalStorageVolumesOutputList = []
    for child in parent.findall(tag):
        out.append(
            capo_rds.types.additional_storage_volume_output.deserialize_query(child)
        )
    return out
