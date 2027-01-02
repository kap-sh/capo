"""Generated from Smithy shape ``com.amazonaws.rds#ValidStorageOptionsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.valid_storage_options

ValidStorageOptionsList: TypeAlias = list[
    "capo_rds.types.valid_storage_options.ValidStorageOptions"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ValidStorageOptionsList:
    import capo_rds.types.valid_storage_options

    out: ValidStorageOptionsList = []
    for child in el.findall("ValidStorageOptions"):
        out.append(capo_rds.types.valid_storage_options._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> ValidStorageOptionsList:
    import capo_rds.types.valid_storage_options

    out: ValidStorageOptionsList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.valid_storage_options._deserialize_query(child))
    return out
