"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#DeleteCredentialProviderPoolRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.credential_provider_pool_identifier


class DeleteCredentialProviderPoolRequest(TypedDict, closed=True):
    credential_provider_pool_identifier: "capo_credentialbroker_control.types.credential_provider_pool_identifier.CredentialProviderPoolIdentifier"
    """<p>Identifies a credential provider pool. Accepts either the pool's ARN or its service-generated ID; both refer to the same pool.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteCredentialProviderPoolRequest) -> dict:
    out: dict = {}
    out["credentialProviderPoolIdentifier"] = value[
        "credential_provider_pool_identifier"
    ]
    return out


def deserialize_json(data: dict) -> DeleteCredentialProviderPoolRequest:
    out: DeleteCredentialProviderPoolRequest = {}  # type: ignore[typeddict-item]
    if data.get("credentialProviderPoolIdentifier") is not None:
        out["credential_provider_pool_identifier"] = data[
            "credentialProviderPoolIdentifier"
        ]
    else:
        out["credential_provider_pool_identifier"] = ""
    return out
