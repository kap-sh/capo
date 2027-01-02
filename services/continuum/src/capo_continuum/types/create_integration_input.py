"""Generated from Smithy shape ``com.amazonaws.continuum#CreateIntegrationInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.integration_client_token
    import capo_continuum.types.integration_name
    import capo_continuum.types.kms_key_id
    import capo_continuum.types.provider_configuration
    import capo_continuum.types.tag_map


class CreateIntegrationInput(TypedDict, closed=True):
    client_token: NotRequired[
        "capo_continuum.types.integration_client_token.IntegrationClientToken"
    ]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""
    name: "capo_continuum.types.integration_name.IntegrationName"
    """<p>The name of the resource.</p>"""
    provider_configuration: (
        "capo_continuum.types.provider_configuration.ProviderConfiguration"
    )
    """<p>Provider-specific configuration. Exactly one union member is set.</p>"""
    kms_key_id: NotRequired["capo_continuum.types.kms_key_id.KmsKeyId"]
    """<p>Identifies a customer managed KMS key. On create, accepts a key ID, key ARN, alias name, or alias ARN. On read, the service returns the resolved key ARN.</p>"""
    tags: NotRequired["capo_continuum.types.tag_map.TagMap"]
    """<p>The tags on a resource, as a map of tag keys to tag values. A resource carries at most 50 tags of your own, plus up to 3 <code>aws:cloudformation:</code> tags when a CloudFormation stack creates it.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateIntegrationInput) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    out["name"] = value["name"]
    import capo_continuum.types.provider_configuration

    out["providerConfiguration"] = (
        capo_continuum.types.provider_configuration._serialize_json(
            value["provider_configuration"]
        )
    )
    if "kms_key_id" in value:
        out["kmsKeyId"] = value["kms_key_id"]
    if "tags" in value:
        import capo_continuum.types.tag_map

        out["tags"] = capo_continuum.types.tag_map._serialize_json(value["tags"])
    return out


def _redact_sensitive(value: CreateIntegrationInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "provider_configuration" in value:
        import capo_continuum.types.provider_configuration

        out["provider_configuration"] = (
            capo_continuum.types.provider_configuration._redact_sensitive(
                value["provider_configuration"]
            )
        )
    return out
