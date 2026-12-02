"""Generated from Smithy shape ``com.amazonaws.elbproxy#CertificateAssociationStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.certificate_association_status_code
    import capo_elb_proxy.types.certificate_association_status_reason_list


class CertificateAssociationStatus(TypedDict, closed=True):
    code: "capo_elb_proxy.types.certificate_association_status_code.CertificateAssociationStatusCode"
    """The status code of the association."""
    reasons: "capo_elb_proxy.types.certificate_association_status_reason_list.CertificateAssociationStatusReasonList"
    """The reasons for the current status of the association."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CertificateAssociationStatus) -> dict:
    out: dict = {}
    import capo_elb_proxy.types.certificate_association_status_code

    out["code"] = (
        capo_elb_proxy.types.certificate_association_status_code.serialize_cbor(
            value["code"]
        )
    )
    import capo_elb_proxy.types.certificate_association_status_reason_list

    out["reasons"] = (
        capo_elb_proxy.types.certificate_association_status_reason_list.serialize_cbor(
            value["reasons"]
        )
    )
    return out


def deserialize_cbor(data: dict) -> CertificateAssociationStatus:
    out: CertificateAssociationStatus = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        import capo_elb_proxy.types.certificate_association_status_code

        out["code"] = (
            capo_elb_proxy.types.certificate_association_status_code.deserialize_cbor(
                data["code"]
            )
        )
    else:
        import typing

        out["code"] = typing.cast(
            "capo_elb_proxy.types.certificate_association_status_code.CertificateAssociationStatusCode",
            "",
        )
    if data.get("reasons") is not None:
        import capo_elb_proxy.types.certificate_association_status_reason_list

        out["reasons"] = (
            capo_elb_proxy.types.certificate_association_status_reason_list.deserialize_cbor(
                data["reasons"]
            )
        )
    else:
        out["reasons"] = []
    return out
