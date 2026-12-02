"""Generated from Smithy shape ``com.amazonaws.credentialbroker#GetApiKeyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker.types.credential_provider_arn


class GetApiKeyRequest(TypedDict, closed=True):
    credential_provider_arn: (
        "capo_credentialbroker.types.credential_provider_arn.CredentialProviderArn"
    )
    """<p>Amazon Resource Name of the credential provider to obtain the key from. The provider must be an API key provider and must be READY.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetApiKeyRequest) -> dict:
    out: dict = {}
    out["credentialProviderArn"] = value["credential_provider_arn"]
    return out


def deserialize_json(data: dict) -> GetApiKeyRequest:
    out: GetApiKeyRequest = {}  # type: ignore[typeddict-item]
    if data.get("credentialProviderArn") is not None:
        out["credential_provider_arn"] = data["credentialProviderArn"]
    else:
        out["credential_provider_arn"] = ""
    return out
