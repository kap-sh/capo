"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#DeleteCredentialProviderResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.credential_provider_arn
    import capo_credentialbroker_control.types.credential_provider_id
    import capo_credentialbroker_control.types.credential_provider_pool_id
    import capo_credentialbroker_control.types.provider_status
    import capo_credentialbroker_control.types.provider_type


class DeleteCredentialProviderResponse(TypedDict, closed=True):
    credential_provider_arn: "capo_credentialbroker_control.types.credential_provider_arn.CredentialProviderArn"
    """<p>Amazon Resource Name of a credential provider. Service-generated and stable for the life of the provider. The ARN embeds the parent pool, so it identifies the provider on its own without a separate pool identifier. Use it in IAM policies and anywhere an operation accepts a credential provider identifier.</p>"""
    credential_provider_id: "capo_credentialbroker_control.types.credential_provider_id.CredentialProviderId"
    """<p>Service-generated identifier of a credential provider. Opaque and stable for the life of the provider, and unique within its parent pool. Accepted anywhere an operation takes a provider identifier, in place of the provider's ARN.</p>"""
    credential_provider_pool_id: "capo_credentialbroker_control.types.credential_provider_pool_id.CredentialProviderPoolId"
    """<p>Service-generated identifier of a credential provider pool. Opaque and stable for the life of the pool. Accepted anywhere an operation takes a pool identifier, in place of the pool's ARN.</p>"""
    provider_type: "capo_credentialbroker_control.types.provider_type.ProviderType"
    """<p>The kind of credential a provider obtains and the configuration it requires. Fixed when the provider is created and cannot be changed by a later update. New values may be added over time.</p>"""
    status: "capo_credentialbroker_control.types.provider_status.ProviderStatus"
    """<p>The provider transitions to DELETING while asynchronous cleanup completes.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteCredentialProviderResponse) -> dict:
    out: dict = {}
    out["credentialProviderArn"] = value["credential_provider_arn"]
    out["credentialProviderId"] = value["credential_provider_id"]
    out["credentialProviderPoolId"] = value["credential_provider_pool_id"]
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
    return out


def deserialize_json(data: dict) -> DeleteCredentialProviderResponse:
    out: DeleteCredentialProviderResponse = {}  # type: ignore[typeddict-item]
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
    return out
