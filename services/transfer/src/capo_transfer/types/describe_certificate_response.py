"""Generated from Smithy shape ``com.amazonaws.transfer#DescribeCertificateResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_transfer.errors import DeserializationError

if TYPE_CHECKING:
    import capo_transfer.types.described_certificate


class DescribeCertificateResponse(TypedDict, closed=True):
    certificate: "capo_transfer.types.described_certificate.DescribedCertificate"
    """<p>The details for the specified certificate, returned as an object.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeCertificateResponse:
    out: DescribeCertificateResponse = {}  # type: ignore[typeddict-item]
    if data.get("Certificate") is not None:
        import capo_transfer.types.described_certificate

        out["certificate"] = (
            capo_transfer.types.described_certificate._deserialize_aws_json_1_1(
                data["Certificate"]
            )
        )
    else:
        raise DeserializationError("DescribeCertificateResponse.certificate required")
    return out


def _redact_sensitive(value: DescribeCertificateResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "certificate" in value:
        import capo_transfer.types.described_certificate

        out["certificate"] = (
            capo_transfer.types.described_certificate._redact_sensitive(
                value["certificate"]
            )
        )
    return out
