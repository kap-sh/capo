"""Generated from Smithy shape ``com.amazonaws.redshift#DataShareAssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.data_share_association

DataShareAssociationList: TypeAlias = list[
    "capo_redshift.types.data_share_association.DataShareAssociation"
]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> DataShareAssociationList:
    import capo_redshift.types.data_share_association

    out: DataShareAssociationList = []
    for child in el.findall("member"):
        out.append(capo_redshift.types.data_share_association.deserialize_query(child))
    return out


def deserialize_query_flat(parent: Element, tag: str) -> DataShareAssociationList:
    import capo_redshift.types.data_share_association

    out: DataShareAssociationList = []
    for child in parent.findall(tag):
        out.append(capo_redshift.types.data_share_association.deserialize_query(child))
    return out
