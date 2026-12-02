"""Generated from Smithy shape ``com.amazonaws.elbproxy#CertificateAssociation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elb_proxy.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_elb_proxy.types.certificate_arn
    import capo_elb_proxy.types.certificate_association_status


class CertificateAssociation(TypedDict, closed=True):
    certificate_arn: "capo_elb_proxy.types.certificate_arn.CertificateArn"
    """The Amazon Resource Name (ARN) of the ACM certificate."""
    status: "capo_elb_proxy.types.certificate_association_status.CertificateAssociationStatus"
    """The status of the association."""
    created_at: NotRequired["datetime.datetime"]
    """The date and time that the association was created."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CertificateAssociation) -> dict:
    out: dict = {}
    out["certificateArn"] = value["certificate_arn"]
    import capo_elb_proxy.types.certificate_association_status

    out["status"] = capo_elb_proxy.types.certificate_association_status.serialize_cbor(
        value["status"]
    )
    if "created_at" in value:
        import capo_elb_proxy.types._prelude.timestamp

        out["createdAt"] = capo_elb_proxy.types._prelude.timestamp.serialize_cbor(
            value["created_at"]
        )
    return out


def deserialize_cbor(data: dict) -> CertificateAssociation:
    out: CertificateAssociation = {}  # type: ignore[typeddict-item]
    if data.get("certificateArn") is not None:
        out["certificate_arn"] = data["certificateArn"]
    else:
        out["certificate_arn"] = ""
    if data.get("status") is not None:
        import capo_elb_proxy.types.certificate_association_status

        out["status"] = (
            capo_elb_proxy.types.certificate_association_status.deserialize_cbor(
                data["status"]
            )
        )
    else:
        raise DeserializationError("CertificateAssociation.status required")
    if data.get("createdAt") is not None:
        import capo_elb_proxy.types._prelude.timestamp

        out["created_at"] = capo_elb_proxy.types._prelude.timestamp.deserialize_cbor(
            data["createdAt"]
        )
    return out
