"""Generated from Smithy shape ``com.amazonaws.rds#CertificateList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.certificate

CertificateList: TypeAlias = list["capo_rds.types.certificate.Certificate"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CertificateList:
    import capo_rds.types.certificate

    out: CertificateList = []
    for child in el.findall("Certificate"):
        out.append(capo_rds.types.certificate._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> CertificateList:
    import capo_rds.types.certificate

    out: CertificateList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.certificate._deserialize_query(child))
    return out
