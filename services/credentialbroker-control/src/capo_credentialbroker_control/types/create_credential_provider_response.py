"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#CreateCredentialProviderResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_credentialbroker_control.types.credential_provider_arn
    import capo_credentialbroker_control.types.credential_provider_configuration_output
    import capo_credentialbroker_control.types.credential_provider_id
    import capo_credentialbroker_control.types.credential_provider_pool_id
    import capo_credentialbroker_control.types.provider_name
    import capo_credentialbroker_control.types.provider_status
    import capo_credentialbroker_control.types.provider_type
    import capo_credentialbroker_control.types.status_reason
    import capo_credentialbroker_control.types.tag_map


class CreateCredentialProviderResponse(TypedDict, closed=True):
    credential_provider_arn: "capo_credentialbroker_control.types.credential_provider_arn.CredentialProviderArn"
    """<p>Amazon Resource Name of a credential provider. Service-generated and stable for the life of the provider. The ARN embeds the parent pool, so it identifies the provider on its own without a separate pool identifier. Use it in IAM policies and anywhere an operation accepts a credential provider identifier.</p>"""
    credential_provider_id: "capo_credentialbroker_control.types.credential_provider_id.CredentialProviderId"
    """<p>Service-generated identifier of a credential provider. Opaque and stable for the life of the provider, and unique within its parent pool. Accepted anywhere an operation takes a provider identifier, in place of the provider's ARN.</p>"""
    credential_provider_pool_id: "capo_credentialbroker_control.types.credential_provider_pool_id.CredentialProviderPoolId"
    """<p>Service-generated identifier of a credential provider pool. Opaque and stable for the life of the pool. Accepted anywhere an operation takes a pool identifier, in place of the pool's ARN.</p>"""
    name: "capo_credentialbroker_control.types.provider_name.ProviderName"
    """<p>The name of a credential provider. Must be unique among the providers that currently exist in the same pool, and can be changed after creation with UpdateCredentialProvider. A deleted provider's name becomes available for reuse.</p>"""
    provider_type: "capo_credentialbroker_control.types.provider_type.ProviderType"
    """<p>The kind of credential a provider obtains and the configuration it requires. Fixed when the provider is created and cannot be changed by a later update. New values may be added over time.</p>"""
    status: "capo_credentialbroker_control.types.provider_status.ProviderStatus"
    """<p>Lifecycle status of a credential provider. Create, update, and delete are asynchronous: the operation returns immediately with a transitional status, and the provider reaches <code>READY</code> or <code>FAILED</code> on its own. Poll <code>GetCredentialProvider</code> to observe the transition. New values may be added over time, so treat an unrecognized value as "still settling" rather than an error.</p>"""
    provider_configuration: NotRequired[
        "capo_credentialbroker_control.types.credential_provider_configuration_output.CredentialProviderConfigurationOutput"
    ]
    """<p>Type-specific resolved configuration with redacted secrets.</p>"""
    status_reason: NotRequired[
        "capo_credentialbroker_control.types.status_reason.StatusReason"
    ]
    """<p>Explains why a resource is in a non-terminal status (e.g., FAILED, DELETING).</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>When the credential provider was created.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>When the credential provider was last modified. Equal to <code>createdAt</code> until the first successful update.</p>"""
    tags: NotRequired["capo_credentialbroker_control.types.tag_map.TagMap"]
    """<p>Tags attached to a resource, as key-value pairs. Keys are unique within a resource and are case-sensitive. Use tags to categorize resources and to control access with tag-based IAM policies.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateCredentialProviderResponse) -> dict:
    out: dict = {}
    out["credentialProviderArn"] = value["credential_provider_arn"]
    out["credentialProviderId"] = value["credential_provider_id"]
    out["credentialProviderPoolId"] = value["credential_provider_pool_id"]
    out["name"] = value["name"]
    import capo_credentialbroker_control.types.provider_type

    out["providerType"] = (
        capo_credentialbroker_control.types.provider_type.serialize_json(
            value["provider_type"]
        )
    )
    import capo_credentialbroker_control.types.provider_status

    out["status"] = capo_credentialbroker_control.types.provider_status.serialize_json(
        value["status"]
    )
    if "provider_configuration" in value:
        import capo_credentialbroker_control.types.credential_provider_configuration_output

        out["providerConfiguration"] = (
            capo_credentialbroker_control.types.credential_provider_configuration_output.serialize_json(
                value["provider_configuration"]
            )
        )
    if "status_reason" in value:
        out["statusReason"] = value["status_reason"]
    if "created_at" in value:
        import capo_credentialbroker_control.types._prelude.timestamp

        out["createdAt"] = (
            capo_credentialbroker_control.types._prelude.timestamp.serialize_json(
                value["created_at"]
            )
        )
    if "updated_at" in value:
        import capo_credentialbroker_control.types._prelude.timestamp

        out["updatedAt"] = (
            capo_credentialbroker_control.types._prelude.timestamp.serialize_json(
                value["updated_at"]
            )
        )
    if "tags" in value:
        import capo_credentialbroker_control.types.tag_map

        out["tags"] = capo_credentialbroker_control.types.tag_map.serialize_json(
            value["tags"]
        )
    return out


def deserialize_json(data: dict) -> CreateCredentialProviderResponse:
    out: CreateCredentialProviderResponse = {}  # type: ignore[typeddict-item]
    if data.get("credentialProviderArn") is not None:
        out["credential_provider_arn"] = data["credentialProviderArn"]
    else:
        out["credential_provider_arn"] = ""
    if data.get("credentialProviderId") is not None:
        out["credential_provider_id"] = data["credentialProviderId"]
    else:
        out["credential_provider_id"] = ""
    if data.get("credentialProviderPoolId") is not None:
        out["credential_provider_pool_id"] = data["credentialProviderPoolId"]
    else:
        out["credential_provider_pool_id"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("providerType") is not None:
        import capo_credentialbroker_control.types.provider_type

        out["provider_type"] = (
            capo_credentialbroker_control.types.provider_type.deserialize_json(
                data["providerType"]
            )
        )
    else:
        import typing

        out["provider_type"] = typing.cast(
            "capo_credentialbroker_control.types.provider_type.ProviderType", ""
        )
    if data.get("status") is not None:
        import capo_credentialbroker_control.types.provider_status

        out["status"] = (
            capo_credentialbroker_control.types.provider_status.deserialize_json(
                data["status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_credentialbroker_control.types.provider_status.ProviderStatus", ""
        )
    if data.get("providerConfiguration") is not None:
        import capo_credentialbroker_control.types.credential_provider_configuration_output

        out["provider_configuration"] = (
            capo_credentialbroker_control.types.credential_provider_configuration_output.deserialize_json(
                data["providerConfiguration"]
            )
        )
    if data.get("statusReason") is not None:
        out["status_reason"] = data["statusReason"]
    if data.get("createdAt") is not None:
        import capo_credentialbroker_control.types._prelude.timestamp

        out["created_at"] = (
            capo_credentialbroker_control.types._prelude.timestamp.deserialize_json(
                data["createdAt"]
            )
        )
    if data.get("updatedAt") is not None:
        import capo_credentialbroker_control.types._prelude.timestamp

        out["updated_at"] = (
            capo_credentialbroker_control.types._prelude.timestamp.deserialize_json(
                data["updatedAt"]
            )
        )
    if data.get("tags") is not None:
        import capo_credentialbroker_control.types.tag_map

        out["tags"] = capo_credentialbroker_control.types.tag_map.deserialize_json(
            data["tags"]
        )
    return out
