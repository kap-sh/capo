"""Generated from Smithy shape ``com.amazonaws.iot#DescribeCACertificateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.certificate_id


class DescribeCACertificateRequest(TypedDict, closed=True):
    certificate_id: "capo_iot.types.certificate_id.CertificateId"
    """<p>The CA certificate identifier.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeCACertificateRequest) -> dict:
    out: dict = {}
    return out
