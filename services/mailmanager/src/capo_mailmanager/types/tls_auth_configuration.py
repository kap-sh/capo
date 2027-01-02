"""Generated from Smithy shape ``com.amazonaws.mailmanager#TlsAuthConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mailmanager.types.trust_store


class TlsAuthConfiguration(TypedDict, closed=True):
    trust_store: NotRequired["capo_mailmanager.types.trust_store.TrustStore"]
    """<p>The trust store configuration for mutual TLS authentication.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TlsAuthConfiguration) -> dict:
    out: dict = {}
    if "trust_store" in value:
        import capo_mailmanager.types.trust_store

        out["TrustStore"] = capo_mailmanager.types.trust_store._serialize_aws_json_1_0(
            value["trust_store"]
        )
    return out


def _deserialize_aws_json_1_0(data: dict) -> TlsAuthConfiguration:
    out: TlsAuthConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("TrustStore") is not None:
        import capo_mailmanager.types.trust_store

        out["trust_store"] = (
            capo_mailmanager.types.trust_store._deserialize_aws_json_1_0(
                data["TrustStore"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TlsAuthConfiguration) -> dict:
    out: dict = {}
    if "trust_store" in value:
        import capo_mailmanager.types.trust_store

        out["TrustStore"] = capo_mailmanager.types.trust_store._serialize_cbor(
            value["trust_store"]
        )
    return out


def _deserialize_cbor(data: dict) -> TlsAuthConfiguration:
    out: TlsAuthConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("TrustStore") is not None:
        import capo_mailmanager.types.trust_store

        out["trust_store"] = capo_mailmanager.types.trust_store._deserialize_cbor(
            data["TrustStore"]
        )
    return out


def _redact_sensitive(value: TlsAuthConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "trust_store" in value:
        import capo_mailmanager.types.trust_store

        out["trust_store"] = capo_mailmanager.types.trust_store._redact_sensitive(
            value["trust_store"]
        )
    return out
