"""Generated from Smithy shape ``com.amazonaws.iot#CancelCertificateTransferRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.certificate_id


class CancelCertificateTransferRequest(TypedDict, closed=True):
    certificate_id: "capo_iot.types.certificate_id.CertificateId"
    """<p>The ID of the certificate. (The last part of the certificate ARN contains the certificate ID.)</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CancelCertificateTransferRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> CancelCertificateTransferRequest:
    out: CancelCertificateTransferRequest = {}  # type: ignore[typeddict-item]
    if data.get("certificateId") is not None:
        out["certificate_id"] = data["certificateId"]
    else:
        out["certificate_id"] = ""
    return out
