"""Generated from Smithy shape ``com.amazonaws.iam#certificateListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.signing_certificate

certificateListType: TypeAlias = list[
    "capo_iam.types.signing_certificate.SigningCertificate"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> certificateListType:
    import capo_iam.types.signing_certificate

    out: certificateListType = []
    for child in el.findall("member"):
        out.append(capo_iam.types.signing_certificate._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> certificateListType:
    import capo_iam.types.signing_certificate

    out: certificateListType = []
    for child in parent.findall(tag):
        out.append(capo_iam.types.signing_certificate._deserialize_query(child))
    return out
