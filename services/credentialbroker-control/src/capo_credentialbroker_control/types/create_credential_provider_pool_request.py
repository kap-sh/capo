"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#CreateCredentialProviderPoolRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.client_token
    import capo_credentialbroker_control.types.encryption_configuration
    import capo_credentialbroker_control.types.identity_center_configuration
    import capo_credentialbroker_control.types.pool_name
    import capo_credentialbroker_control.types.tag_map


class CreateCredentialProviderPoolRequest(TypedDict, closed=True):
    name: "capo_credentialbroker_control.types.pool_name.PoolName"
    """<p>The name for the credential provider pool. Must be unique among the pools that currently exist in your account. You can change it later with UpdateCredentialProviderPool.</p>"""
    client_token: NotRequired[
        "capo_credentialbroker_control.types.client_token.ClientToken"
    ]
    """<p>SDK auto-populates; enables safe retries.</p>"""
    encryption_configuration: NotRequired[
        "capo_credentialbroker_control.types.encryption_configuration.EncryptionConfiguration"
    ]
    """<p>How cached tokens are encrypted at rest for the providers in this pool. Omit to encrypt with a service-owned key. Each provider in the pool uses this configuration unless it overrides it with a customer managed key of its own.</p>"""
    identity_center_configuration: NotRequired[
        "capo_credentialbroker_control.types.identity_center_configuration.IdentityCenterConfiguration"
    ]
    """<p>Links a credential provider pool to an IAM Identity Center instance, so that providers in the pool can issue credentials for the identity in the caller's Identity Center session. A pool can be associated with at most one instance. Associating an instance creates an Identity Center application that the pool owns; every provider in the pool reports that same application.</p>"""
    tags: NotRequired["capo_credentialbroker_control.types.tag_map.TagMap"]
    """<p>Tags attached to a resource, as key-value pairs. Keys are unique within a resource and are case-sensitive. Use tags to categorize resources and to control access with tag-based IAM policies.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateCredentialProviderPoolRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "encryption_configuration" in value:
        import capo_credentialbroker_control.types.encryption_configuration

        out["encryptionConfiguration"] = (
            capo_credentialbroker_control.types.encryption_configuration._serialize_json(
                value["encryption_configuration"]
            )
        )
    if "identity_center_configuration" in value:
        import capo_credentialbroker_control.types.identity_center_configuration

        out["identityCenterConfiguration"] = (
            capo_credentialbroker_control.types.identity_center_configuration._serialize_json(
                value["identity_center_configuration"]
            )
        )
    if "tags" in value:
        import capo_credentialbroker_control.types.tag_map

        out["tags"] = capo_credentialbroker_control.types.tag_map._serialize_json(
            value["tags"]
        )
    return out
