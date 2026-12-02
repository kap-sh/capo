"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#DeleteCredentialProviderPoolResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.credential_provider_pool_arn
    import capo_credentialbroker_control.types.credential_provider_pool_id
    import capo_credentialbroker_control.types.status


class DeleteCredentialProviderPoolResponse(TypedDict, closed=True):
    credential_provider_pool_arn: "capo_credentialbroker_control.types.credential_provider_pool_arn.CredentialProviderPoolArn"
    """<p>Amazon Resource Name of a credential provider pool. Service-generated and stable for the life of the pool. Use it in IAM policies and anywhere an operation accepts a pool identifier.</p>"""
    credential_provider_pool_id: "capo_credentialbroker_control.types.credential_provider_pool_id.CredentialProviderPoolId"
    """<p>Service-generated identifier of a credential provider pool. Opaque and stable for the life of the pool. Accepted anywhere an operation takes a pool identifier, in place of the pool's ARN.</p>"""
    status: "capo_credentialbroker_control.types.status.Status"
    """<p>Delete is asynchronous; the pool transitions to DELETING.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteCredentialProviderPoolResponse) -> dict:
    out: dict = {}
    out["credentialProviderPoolArn"] = value["credential_provider_pool_arn"]
    out["credentialProviderPoolId"] = value["credential_provider_pool_id"]
    import capo_credentialbroker_control.types.status

    out["status"] = capo_credentialbroker_control.types.status.serialize_json(
        value["status"]
    )
    return out


def deserialize_json(data: dict) -> DeleteCredentialProviderPoolResponse:
    out: DeleteCredentialProviderPoolResponse = {}  # type: ignore[typeddict-item]
    if data.get("credentialProviderPoolArn") is not None:
        out["credential_provider_pool_arn"] = data["credentialProviderPoolArn"]
    else:
        out["credential_provider_pool_arn"] = ""
    if data.get("credentialProviderPoolId") is not None:
        out["credential_provider_pool_id"] = data["credentialProviderPoolId"]
    else:
        out["credential_provider_pool_id"] = ""
    if data.get("status") is not None:
        import capo_credentialbroker_control.types.status

        out["status"] = capo_credentialbroker_control.types.status.deserialize_json(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_credentialbroker_control.types.status.Status", ""
        )
    return out
