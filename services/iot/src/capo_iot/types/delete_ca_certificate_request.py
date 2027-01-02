"""Generated from Smithy shape ``com.amazonaws.iot#DeleteCACertificateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.certificate_id


class DeleteCACertificateRequest(TypedDict, closed=True):
    certificate_id: "capo_iot.types.certificate_id.CertificateId"
    """<p>The ID of the certificate to delete. (The last part of the certificate ARN contains the certificate ID.)</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteCACertificateRequest) -> dict:
    out: dict = {}
    return out
