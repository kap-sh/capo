"""Generated from Smithy shape ``com.amazonaws.elbproxy#CertificateAssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elb_proxy.types.certificate_association

CertificateAssociationList: TypeAlias = list[
    "capo_elb_proxy.types.certificate_association.CertificateAssociation"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CertificateAssociationList) -> list:
    import capo_elb_proxy.types.certificate_association

    out: list = []
    for item in value:
        out.append(capo_elb_proxy.types.certificate_association.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> CertificateAssociationList:
    import capo_elb_proxy.types.certificate_association

    out: CertificateAssociationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_elb_proxy.types.certificate_association.deserialize_cbor(item))
    return out
