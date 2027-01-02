"""Generated from Smithy shape ``com.amazonaws.redshift#AssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.association

AssociationList: TypeAlias = list["capo_redshift.types.association.Association"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> AssociationList:
    import capo_redshift.types.association

    out: AssociationList = []
    for child in el.findall("Association"):
        out.append(capo_redshift.types.association._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> AssociationList:
    import capo_redshift.types.association

    out: AssociationList = []
    for child in parent.findall(tag):
        out.append(capo_redshift.types.association._deserialize_query(child))
    return out
