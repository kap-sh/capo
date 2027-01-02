"""Generated from Smithy shape ``com.amazonaws.iot#CreateCertificateProviderResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.certificate_provider_arn
    import capo_iot.types.certificate_provider_name


class CreateCertificateProviderResponse(TypedDict, closed=True):
    certificate_provider_name: NotRequired[
        "capo_iot.types.certificate_provider_name.CertificateProviderName"
    ]
    """<p>The name of the certificate provider.</p>"""
    certificate_provider_arn: NotRequired[
        "capo_iot.types.certificate_provider_arn.CertificateProviderArn"
    ]
    """<p>The ARN of the certificate provider.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateCertificateProviderResponse:
    out: CreateCertificateProviderResponse = {}  # type: ignore[typeddict-item]
    if data.get("certificateProviderName") is not None:
        out["certificate_provider_name"] = data["certificateProviderName"]
    if data.get("certificateProviderArn") is not None:
        out["certificate_provider_arn"] = data["certificateProviderArn"]
    return out
