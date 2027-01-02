"""Generated from Smithy shape ``com.amazonaws.workspaces#ConnectionAliasIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.connection_alias_id

ConnectionAliasIdList: TypeAlias = list[
    "capo_workspaces.types.connection_alias_id.ConnectionAliasId"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ConnectionAliasIdList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ConnectionAliasIdList) -> list:
    return list(value)
