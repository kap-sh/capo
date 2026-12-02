"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#DeleteCredentialProviderRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.credential_provider_identifier
    import capo_credentialbroker_control.types.credential_provider_pool_identifier


class DeleteCredentialProviderRequest(TypedDict, closed=True):
    credential_provider_pool_identifier: "capo_credentialbroker_control.types.credential_provider_pool_identifier.CredentialProviderPoolIdentifier"
    """<p>Identifies a credential provider pool. Accepts either the pool's ARN or its service-generated ID; both refer to the same pool.</p>"""
    credential_provider_identifier: "capo_credentialbroker_control.types.credential_provider_identifier.CredentialProviderIdentifier"
    """<p>Identifies a credential provider. Accepts either the provider's ARN or its service-generated ID; both refer to the same provider.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteCredentialProviderRequest) -> dict:
    out: dict = {}
    out["credentialProviderPoolIdentifier"] = value[
        "credential_provider_pool_identifier"
    ]
    out["credentialProviderIdentifier"] = value["credential_provider_identifier"]
    return out


def deserialize_json(data: dict) -> DeleteCredentialProviderRequest:
    out: DeleteCredentialProviderRequest = {}  # type: ignore[typeddict-item]
    if data.get("credentialProviderPoolIdentifier") is not None:
        out["credential_provider_pool_identifier"] = data[
            "credentialProviderPoolIdentifier"
        ]
    else:
        out["credential_provider_pool_identifier"] = ""
    if data.get("credentialProviderIdentifier") is not None:
        out["credential_provider_identifier"] = data["credentialProviderIdentifier"]
    else:
        out["credential_provider_identifier"] = ""
    return out
