"""Generated from Smithy shape ``com.amazonaws.elbproxy#CertificateAssociationStatusReasonList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elb_proxy.types.certificate_association_status_reason

CertificateAssociationStatusReasonList: TypeAlias = list[
    "capo_elb_proxy.types.certificate_association_status_reason.CertificateAssociationStatusReason"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> CertificateAssociationStatusReasonList:
    import capo_elb_proxy.types.certificate_association_status_reason

    out: CertificateAssociationStatusReasonList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_elb_proxy.types.certificate_association_status_reason._deserialize_cbor(
                item
            )
        )
    return out
