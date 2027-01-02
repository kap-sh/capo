"""Generated from Smithy shape ``com.amazonaws.iot#RejectCertificateTransferRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.certificate_id
    import capo_iot.types.message


class RejectCertificateTransferRequest(TypedDict, closed=True):
    certificate_id: "capo_iot.types.certificate_id.CertificateId"
    """<p>The ID of the certificate. (The last part of the certificate ARN contains the certificate ID.)</p>"""
    reject_reason: NotRequired["capo_iot.types.message.Message"]
    """<p>The reason the certificate transfer was rejected.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RejectCertificateTransferRequest) -> dict:
    out: dict = {}
    if "reject_reason" in value:
        out["rejectReason"] = value["reject_reason"]
    return out
