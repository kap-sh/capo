"""Generated from Smithy shape ``com.amazonaws.iot#DescribeCertificateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.certificate_description


class DescribeCertificateResponse(TypedDict, closed=True):
    certificate_description: NotRequired[
        "capo_iot.types.certificate_description.CertificateDescription"
    ]
    """<p>The description of the certificate.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeCertificateResponse:
    out: DescribeCertificateResponse = {}  # type: ignore[typeddict-item]
    if data.get("certificateDescription") is not None:
        import capo_iot.types.certificate_description

        out["certificate_description"] = (
            capo_iot.types.certificate_description._deserialize_json(
                data["certificateDescription"]
            )
        )
    return out
