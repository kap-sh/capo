"""Generated from Smithy shape ``com.amazonaws.cloudsearch#IndexFieldStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudsearch._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudsearch.types.index_field_status

IndexFieldStatusList: TypeAlias = list[
    "capo_cloudsearch.types.index_field_status.IndexFieldStatus"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> IndexFieldStatusList:
    import capo_cloudsearch.types.index_field_status

    out: IndexFieldStatusList = []
    for child in el.findall("member"):
        out.append(capo_cloudsearch.types.index_field_status._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> IndexFieldStatusList:
    import capo_cloudsearch.types.index_field_status

    out: IndexFieldStatusList = []
    for child in parent.findall(tag):
        out.append(capo_cloudsearch.types.index_field_status._deserialize_query(child))
    return out
