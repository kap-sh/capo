"""Generated from Smithy shape ``com.amazonaws.neptune#ValidStorageOptionsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.valid_storage_options

ValidStorageOptionsList: TypeAlias = list[
    "capo_neptune.types.valid_storage_options.ValidStorageOptions"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ValidStorageOptionsList:
    import capo_neptune.types.valid_storage_options

    out: ValidStorageOptionsList = []
    for child in el.findall("ValidStorageOptions"):
        out.append(capo_neptune.types.valid_storage_options._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> ValidStorageOptionsList:
    import capo_neptune.types.valid_storage_options

    out: ValidStorageOptionsList = []
    for child in parent.findall(tag):
        out.append(capo_neptune.types.valid_storage_options._deserialize_query(child))
    return out
