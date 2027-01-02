"""Generated from Smithy shape ``com.amazonaws.keyspaces#UpdateKeyspaceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_keyspaces.types.client_side_timestamps
    import capo_keyspaces.types.keyspace_name
    import capo_keyspaces.types.replication_specification


class UpdateKeyspaceRequest(TypedDict, closed=True):
    keyspace_name: "capo_keyspaces.types.keyspace_name.KeyspaceName"
    """<p> The name of the keyspace. </p>"""
    replication_specification: (
        "capo_keyspaces.types.replication_specification.ReplicationSpecification"
    )
    client_side_timestamps: NotRequired[
        "capo_keyspaces.types.client_side_timestamps.ClientSideTimestamps"
    ]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UpdateKeyspaceRequest) -> dict:
    out: dict = {}
    out["keyspaceName"] = value["keyspace_name"]
    import capo_keyspaces.types.replication_specification

    out["replicationSpecification"] = (
        capo_keyspaces.types.replication_specification._serialize_aws_json_1_0(
            value["replication_specification"]
        )
    )
    if "client_side_timestamps" in value:
        import capo_keyspaces.types.client_side_timestamps

        out["clientSideTimestamps"] = (
            capo_keyspaces.types.client_side_timestamps._serialize_aws_json_1_0(
                value["client_side_timestamps"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateKeyspaceRequest) -> dict:
    out: dict = {}
    out["keyspaceName"] = value["keyspace_name"]
    import capo_keyspaces.types.replication_specification

    out["replicationSpecification"] = (
        capo_keyspaces.types.replication_specification._serialize_cbor(
            value["replication_specification"]
        )
    )
    if "client_side_timestamps" in value:
        import capo_keyspaces.types.client_side_timestamps

        out["clientSideTimestamps"] = (
            capo_keyspaces.types.client_side_timestamps._serialize_cbor(
                value["client_side_timestamps"]
            )
        )
    return out
