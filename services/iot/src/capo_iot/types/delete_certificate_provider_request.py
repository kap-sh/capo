"""Generated from Smithy shape ``com.amazonaws.iot#DeleteCertificateProviderRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.certificate_provider_name


class DeleteCertificateProviderRequest(TypedDict, closed=True):
    certificate_provider_name: (
        "capo_iot.types.certificate_provider_name.CertificateProviderName"
    )
    """<p>The name of the certificate provider.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteCertificateProviderRequest) -> dict:
    out: dict = {}
    return out
