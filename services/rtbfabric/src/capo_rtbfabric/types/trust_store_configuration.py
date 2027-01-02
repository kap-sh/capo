"""Generated from Smithy shape ``com.amazonaws.rtbfabric#TrustStoreConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_rtbfabric.types.certificate_authority_certificates


class TrustStoreConfiguration(TypedDict, closed=True):
    certificate_authority_certificates: "capo_rtbfabric.types.certificate_authority_certificates.CertificateAuthorityCertificates"
    """<p>The certificate authority certificate.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TrustStoreConfiguration) -> dict:
    out: dict = {}
    import capo_rtbfabric.types.certificate_authority_certificates

    out["certificateAuthorityCertificates"] = (
        capo_rtbfabric.types.certificate_authority_certificates._serialize_json(
            value["certificate_authority_certificates"]
        )
    )
    return out


def _deserialize_json(data: dict) -> TrustStoreConfiguration:
    out: TrustStoreConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("certificateAuthorityCertificates") is not None:
        import capo_rtbfabric.types.certificate_authority_certificates

        out["certificate_authority_certificates"] = (
            capo_rtbfabric.types.certificate_authority_certificates._deserialize_json(
                data["certificateAuthorityCertificates"]
            )
        )
    else:
        out["certificate_authority_certificates"] = []
    return out


def _redact_sensitive(value: TrustStoreConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "certificate_authority_certificates" in value:
        import capo_rtbfabric.types.certificate_authority_certificates

        out["certificate_authority_certificates"] = (
            capo_rtbfabric.types.certificate_authority_certificates._redact_sensitive(
                value["certificate_authority_certificates"]
            )
        )
    return out
