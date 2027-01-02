"""Generated from Smithy shape ``com.amazonaws.iam#serverCertificateMetadataListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.server_certificate_metadata

serverCertificateMetadataListType: TypeAlias = list[
    "capo_iam.types.server_certificate_metadata.ServerCertificateMetadata"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> serverCertificateMetadataListType:
    import capo_iam.types.server_certificate_metadata

    out: serverCertificateMetadataListType = []
    for child in el.findall("member"):
        out.append(capo_iam.types.server_certificate_metadata._deserialize_query(child))
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> serverCertificateMetadataListType:
    import capo_iam.types.server_certificate_metadata

    out: serverCertificateMetadataListType = []
    for child in parent.findall(tag):
        out.append(capo_iam.types.server_certificate_metadata._deserialize_query(child))
    return out
