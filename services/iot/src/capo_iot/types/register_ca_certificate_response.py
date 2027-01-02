"""Generated from Smithy shape ``com.amazonaws.iot#RegisterCACertificateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.certificate_arn
    import capo_iot.types.certificate_id


class RegisterCACertificateResponse(TypedDict, closed=True):
    certificate_arn: NotRequired["capo_iot.types.certificate_arn.CertificateArn"]
    """<p>The CA certificate ARN.</p>"""
    certificate_id: NotRequired["capo_iot.types.certificate_id.CertificateId"]
    """<p>The CA certificate identifier.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RegisterCACertificateResponse:
    out: RegisterCACertificateResponse = {}  # type: ignore[typeddict-item]
    if data.get("certificateArn") is not None:
        out["certificate_arn"] = data["certificateArn"]
    if data.get("certificateId") is not None:
        out["certificate_id"] = data["certificateId"]
    return out
