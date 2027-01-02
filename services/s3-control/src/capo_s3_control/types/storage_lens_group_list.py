"""Generated from Smithy shape ``com.amazonaws.s3control#StorageLensGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.list_storage_lens_group_entry

StorageLensGroupList: TypeAlias = list[
    "capo_s3_control.types.list_storage_lens_group_entry.ListStorageLensGroupEntry"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> StorageLensGroupList:
    import capo_s3_control.types.list_storage_lens_group_entry

    out: StorageLensGroupList = []
    for child in el.findall("StorageLensGroup"):
        out.append(
            capo_s3_control.types.list_storage_lens_group_entry._deserialize_xml(child)
        )
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> StorageLensGroupList:
    import capo_s3_control.types.list_storage_lens_group_entry

    out: StorageLensGroupList = []
    for child in parent.findall(tag):
        out.append(
            capo_s3_control.types.list_storage_lens_group_entry._deserialize_xml(child)
        )
    return out
