"""Generated from Smithy shape ``com.amazonaws.cloudextensions#ExtensionKey``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.key_id
    import capo_cloudextensions.types.secret_key


class ExtensionKey(TypedDict, closed=True):
    access_key_id: NotRequired["capo_cloudextensions.types.key_id.KeyId"]
    """The service-generated SigV4 access key id. Set by the service; a value supplied in a request is ignored."""
    secret_key: NotRequired["capo_cloudextensions.types.secret_key.SecretKey"]
    """The SigV4 secret key, supplied inline or by reference to a Secrets Manager secret. If omitted, the service generates a literal; an update that supplies no secret key rotates it."""


# --- restJson1 ser/de ---
def _serialize_json(value: ExtensionKey) -> dict:
    out: dict = {}
    if "access_key_id" in value:
        out["accessKeyId"] = value["access_key_id"]
    if "secret_key" in value:
        import capo_cloudextensions.types.secret_key

        out["secretKey"] = capo_cloudextensions.types.secret_key._serialize_json(
            value["secret_key"]
        )
    return out


def _deserialize_json(data: dict) -> ExtensionKey:
    out: ExtensionKey = {}  # type: ignore[typeddict-item]
    if data.get("accessKeyId") is not None:
        out["access_key_id"] = data["accessKeyId"]
    if data.get("secretKey") is not None:
        import capo_cloudextensions.types.secret_key

        out["secret_key"] = capo_cloudextensions.types.secret_key._deserialize_json(
            data["secretKey"]
        )
    return out


def _redact_sensitive(value: ExtensionKey) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "secret_key" in value:
        import capo_cloudextensions.types.secret_key

        out["secret_key"] = capo_cloudextensions.types.secret_key._redact_sensitive(
            value["secret_key"]
        )
    return out
