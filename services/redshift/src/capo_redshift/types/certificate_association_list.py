"""Generated from Smithy shape ``com.amazonaws.redshift#CertificateAssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.certificate_association

CertificateAssociationList: TypeAlias = list[
    "capo_redshift.types.certificate_association.CertificateAssociation"
]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> CertificateAssociationList:
    import capo_redshift.types.certificate_association

    out: CertificateAssociationList = []
    for child in el.findall("CertificateAssociation"):
        out.append(capo_redshift.types.certificate_association.deserialize_query(child))
    return out


def deserialize_query_flat(parent: Element, tag: str) -> CertificateAssociationList:
    import capo_redshift.types.certificate_association

    out: CertificateAssociationList = []
    for child in parent.findall(tag):
        out.append(capo_redshift.types.certificate_association.deserialize_query(child))
    return out
