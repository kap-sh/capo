"""Generated from Smithy shape ``com.amazonaws.elbproxy#CertificateAssociationStatusReasonList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elb_proxy.types.certificate_association_status_reason

CertificateAssociationStatusReasonList: TypeAlias = list[
    "capo_elb_proxy.types.certificate_association_status_reason.CertificateAssociationStatusReason"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CertificateAssociationStatusReasonList) -> list:
    import capo_elb_proxy.types.certificate_association_status_reason

    out: list = []
    for item in value:
        out.append(
            capo_elb_proxy.types.certificate_association_status_reason.serialize_cbor(
                item
            )
        )
    return out


def deserialize_cbor(data: list) -> CertificateAssociationStatusReasonList:
    import capo_elb_proxy.types.certificate_association_status_reason

    out: CertificateAssociationStatusReasonList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_elb_proxy.types.certificate_association_status_reason.deserialize_cbor(
                item
            )
        )
    return out
