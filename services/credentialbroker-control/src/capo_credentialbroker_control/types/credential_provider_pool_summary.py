"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#CredentialProviderPoolSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_credentialbroker_control.types.credential_provider_pool_arn
    import capo_credentialbroker_control.types.credential_provider_pool_id
    import capo_credentialbroker_control.types.pool_name
    import capo_credentialbroker_control.types.status


class CredentialProviderPoolSummary(TypedDict, closed=True):
    credential_provider_pool_arn: "capo_credentialbroker_control.types.credential_provider_pool_arn.CredentialProviderPoolArn"
    """<p>Amazon Resource Name of a credential provider pool. Service-generated and stable for the life of the pool. Use it in IAM policies and anywhere an operation accepts a pool identifier.</p>"""
    credential_provider_pool_id: "capo_credentialbroker_control.types.credential_provider_pool_id.CredentialProviderPoolId"
    """<p>Service-generated identifier of a credential provider pool. Opaque and stable for the life of the pool. Accepted anywhere an operation takes a pool identifier, in place of the pool's ARN.</p>"""
    name: "capo_credentialbroker_control.types.pool_name.PoolName"
    """<p>The name of a credential provider pool. Must be unique among the pools that currently exist in your account, and can be changed after creation with UpdateCredentialProviderPool. A deleted pool's name becomes available for reuse.</p>"""
    status: "capo_credentialbroker_control.types.status.Status"
    """<p>Lifecycle status of a resource. Create, update, and delete are asynchronous: the operation returns immediately with a transitional status, and the resource reaches <code>READY</code> or <code>FAILED</code> on its own. Poll with the matching <code>Get</code> operation to observe the transition. New values may be added over time, so treat an unrecognized value as "still settling" rather than an error.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>When the pool was created.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>When the pool was last modified. Equal to <code>createdAt</code> until the first successful update.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CredentialProviderPoolSummary) -> dict:
    out: dict = {}
    out["credentialProviderPoolArn"] = value["credential_provider_pool_arn"]
    out["credentialProviderPoolId"] = value["credential_provider_pool_id"]
    out["name"] = value["name"]
    import capo_credentialbroker_control.types.status

    out["status"] = capo_credentialbroker_control.types.status.serialize_json(
        value["status"]
    )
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
    return out


def deserialize_json(data: dict) -> CredentialProviderPoolSummary:
    out: CredentialProviderPoolSummary = {}  # type: ignore[typeddict-item]
    if data.get("credentialProviderPoolArn") is not None:
        out["credential_provider_pool_arn"] = data["credentialProviderPoolArn"]
    else:
        out["credential_provider_pool_arn"] = ""
    if data.get("credentialProviderPoolId") is not None:
        out["credential_provider_pool_id"] = data["credentialProviderPoolId"]
    else:
        out["credential_provider_pool_id"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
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
    return out
