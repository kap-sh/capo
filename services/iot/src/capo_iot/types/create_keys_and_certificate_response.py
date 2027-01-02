"""Generated from Smithy shape ``com.amazonaws.iot#CreateKeysAndCertificateResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.certificate_arn
    import capo_iot.types.certificate_id
    import capo_iot.types.certificate_pem
    import capo_iot.types.key_pair


class CreateKeysAndCertificateResponse(TypedDict, closed=True):
    certificate_arn: NotRequired["capo_iot.types.certificate_arn.CertificateArn"]
    """<p>The ARN of the certificate.</p>"""
    certificate_id: NotRequired["capo_iot.types.certificate_id.CertificateId"]
    """<p>The ID of the certificate. IoT issues a default subject name for the certificate (for example, IoT Certificate).</p>"""
    certificate_pem: NotRequired["capo_iot.types.certificate_pem.CertificatePem"]
    """<p>The certificate data, in PEM format.</p>"""
    key_pair: NotRequired["capo_iot.types.key_pair.KeyPair"]
    """<p>The generated key pair.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateKeysAndCertificateResponse:
    out: CreateKeysAndCertificateResponse = {}  # type: ignore[typeddict-item]
    if data.get("certificateArn") is not None:
        out["certificate_arn"] = data["certificateArn"]
    if data.get("certificateId") is not None:
        out["certificate_id"] = data["certificateId"]
    if data.get("certificatePem") is not None:
        out["certificate_pem"] = data["certificatePem"]
    if data.get("keyPair") is not None:
        import capo_iot.types.key_pair

        out["key_pair"] = capo_iot.types.key_pair._deserialize_json(data["keyPair"])
    return out


def _redact_sensitive(value: CreateKeysAndCertificateResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "key_pair" in value:
        import capo_iot.types.key_pair

        out["key_pair"] = capo_iot.types.key_pair._redact_sensitive(value["key_pair"])
    return out
