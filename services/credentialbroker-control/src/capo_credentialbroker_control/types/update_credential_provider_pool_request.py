"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#UpdateCredentialProviderPoolRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.credential_provider_pool_identifier
    import capo_credentialbroker_control.types.encryption_configuration
    import capo_credentialbroker_control.types.identity_center_update
    import capo_credentialbroker_control.types.pool_name


class UpdateCredentialProviderPoolRequest(TypedDict, closed=True):
    credential_provider_pool_identifier: "capo_credentialbroker_control.types.credential_provider_pool_identifier.CredentialProviderPoolIdentifier"
    """<p>Identifies a credential provider pool. Accepts either the pool's ARN or its service-generated ID; both refer to the same pool.</p>"""
    name: NotRequired["capo_credentialbroker_control.types.pool_name.PoolName"]
    """<p>Rename the pool. If provided, MUST be unique within the account; omitting leaves the name unchanged.</p>"""
    encryption_configuration: NotRequired[
        "capo_credentialbroker_control.types.encryption_configuration.EncryptionConfiguration"
    ]
    """<p>Changes how cached tokens are encrypted at rest for the providers in this pool. Use it to move between a customer managed key and a service-owned key, or to point at a different customer managed key. Omit to leave the current configuration unchanged. Providers that override the pool with a key of their own are unaffected.</p>"""
    identity_center_update: NotRequired[
        "capo_credentialbroker_control.types.identity_center_update.IdentityCenterUpdate"
    ]
    """<p>Identity Center update action. Omit to preserve existing binding.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateCredentialProviderPoolRequest) -> dict:
    out: dict = {}
    out["credentialProviderPoolIdentifier"] = value[
        "credential_provider_pool_identifier"
    ]
    if "name" in value:
        out["name"] = value["name"]
    if "encryption_configuration" in value:
        import capo_credentialbroker_control.types.encryption_configuration

        out["encryptionConfiguration"] = (
            capo_credentialbroker_control.types.encryption_configuration.serialize_json(
                value["encryption_configuration"]
            )
        )
    if "identity_center_update" in value:
        import capo_credentialbroker_control.types.identity_center_update

        out["identityCenterUpdate"] = (
            capo_credentialbroker_control.types.identity_center_update.serialize_json(
                value["identity_center_update"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdateCredentialProviderPoolRequest:
    out: UpdateCredentialProviderPoolRequest = {}  # type: ignore[typeddict-item]
    if data.get("credentialProviderPoolIdentifier") is not None:
        out["credential_provider_pool_identifier"] = data[
            "credentialProviderPoolIdentifier"
        ]
    else:
        out["credential_provider_pool_identifier"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("encryptionConfiguration") is not None:
        import capo_credentialbroker_control.types.encryption_configuration

        out["encryption_configuration"] = (
            capo_credentialbroker_control.types.encryption_configuration.deserialize_json(
                data["encryptionConfiguration"]
            )
        )
    if data.get("identityCenterUpdate") is not None:
        import capo_credentialbroker_control.types.identity_center_update

        out["identity_center_update"] = (
            capo_credentialbroker_control.types.identity_center_update.deserialize_json(
                data["identityCenterUpdate"]
            )
        )
    return out
