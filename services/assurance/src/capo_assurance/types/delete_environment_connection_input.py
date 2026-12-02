"""Generated from Smithy shape ``com.amazonaws.assurance#DeleteEnvironmentConnectionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.connection_id
    import capo_assurance.types.connection_provider_key
    import capo_assurance.types.environment_arn


class DeleteEnvironmentConnectionInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of this governance environment.</p>"""
    connection_id: NotRequired["capo_assurance.types.connection_id.ConnectionId"]
    """<p>The ID of the GitHub or SharePoint connection to delete, as returned by <code>ListEnvironmentConnections</code>. An Amazon S3 connection has no ID. To delete one, use <code>providerConfig</code>.</p> <p>Specify either <code>connectionId</code> or <code>providerConfig</code>, but not both.</p>"""
    provider_config: NotRequired[
        "capo_assurance.types.connection_provider_key.ConnectionProviderKey"
    ]
    """<p>The connection to delete, identified by the source that it connects to.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteEnvironmentConnectionInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    if "connection_id" in value:
        out["connectionId"] = value["connection_id"]
    if "provider_config" in value:
        import capo_assurance.types.connection_provider_key

        out["providerConfig"] = (
            capo_assurance.types.connection_provider_key.serialize_cbor(
                value["provider_config"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> DeleteEnvironmentConnectionInput:
    out: DeleteEnvironmentConnectionInput = {}  # type: ignore[typeddict-item]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
    if data.get("connectionId") is not None:
        out["connection_id"] = data["connectionId"]
    if data.get("providerConfig") is not None:
        import capo_assurance.types.connection_provider_key

        out["provider_config"] = (
            capo_assurance.types.connection_provider_key.deserialize_cbor(
                data["providerConfig"]
            )
        )
    return out
