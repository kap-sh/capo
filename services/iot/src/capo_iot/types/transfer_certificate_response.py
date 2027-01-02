"""Generated from Smithy shape ``com.amazonaws.iot#TransferCertificateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.certificate_arn


class TransferCertificateResponse(TypedDict, closed=True):
    transferred_certificate_arn: NotRequired[
        "capo_iot.types.certificate_arn.CertificateArn"
    ]
    """<p>The ARN of the certificate.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TransferCertificateResponse:
    out: TransferCertificateResponse = {}  # type: ignore[typeddict-item]
    if data.get("transferredCertificateArn") is not None:
        out["transferred_certificate_arn"] = data["transferredCertificateArn"]
    return out
