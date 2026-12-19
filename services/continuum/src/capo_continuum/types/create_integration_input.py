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
def serialize_json(value: CreateIntegrationInput) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    out["name"] = value["name"]
    import capo_continuum.types.provider_configuration

    out["providerConfiguration"] = (
        capo_continuum.types.provider_configuration.serialize_json(
            value["provider_configuration"]
        )
    )
    if "kms_key_id" in value:
        out["kmsKeyId"] = value["kms_key_id"]
    if "tags" in value:
        import capo_continuum.types.tag_map

        out["tags"] = capo_continuum.types.tag_map.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> CreateIntegrationInput:
    out: CreateIntegrationInput = {}  # type: ignore[typeddict-item]
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("providerConfiguration") is not None:
        import capo_continuum.types.provider_configuration

        out["provider_configuration"] = (
            capo_continuum.types.provider_configuration.deserialize_json(
                data["providerConfiguration"]
            )
        )
    else:
        out["provider_configuration"] = {"$unknown": {"name": ""}}
    if data.get("kmsKeyId") is not None:
        out["kms_key_id"] = data["kmsKeyId"]
    if data.get("tags") is not None:
        import capo_continuum.types.tag_map

        out["tags"] = capo_continuum.types.tag_map.deserialize_json(data["tags"])
    return out


def redact_sensitive(value: CreateIntegrationInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "provider_configuration" in value:
        import capo_continuum.types.provider_configuration

        out["provider_configuration"] = (
            capo_continuum.types.provider_configuration.redact_sensitive(
                value["provider_configuration"]
            )
        )
    return out
