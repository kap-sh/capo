"""Generated from Smithy shape ``com.amazonaws.iot#CACertificate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.ca_certificate_status
    import capo_iot.types.certificate_arn
    import capo_iot.types.certificate_id
    import capo_iot.types.date_type


class CACertificate(TypedDict, closed=True):
    certificate_arn: NotRequired["capo_iot.types.certificate_arn.CertificateArn"]
    """<p>The ARN of the CA certificate.</p>"""
    certificate_id: NotRequired["capo_iot.types.certificate_id.CertificateId"]
    """<p>The ID of the CA certificate.</p>"""
    status: NotRequired["capo_iot.types.ca_certificate_status.CACertificateStatus"]
    """<p>The status of the CA certificate.</p> <p>The status value REGISTER_INACTIVE is deprecated and should not be used.</p>"""
    creation_date: NotRequired["capo_iot.types.date_type.DateType"]
    """<p>The date the CA certificate was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CACertificate:
    out: CACertificate = {}  # type: ignore[typeddict-item]
    if data.get("certificateArn") is not None:
        out["certificate_arn"] = data["certificateArn"]
    if data.get("certificateId") is not None:
        out["certificate_id"] = data["certificateId"]
    if data.get("status") is not None:
        import capo_iot.types.ca_certificate_status

        out["status"] = capo_iot.types.ca_certificate_status._deserialize_json(
            data["status"]
        )
    if data.get("creationDate") is not None:
        import capo_iot.types.date_type

        out["creation_date"] = capo_iot.types.date_type._deserialize_json(
            data["creationDate"]
        )
    return out
