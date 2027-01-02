"""Generated from Smithy shape ``com.amazonaws.workspaces#OAuthScopes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.o_auth_scope

OAuthScopes: TypeAlias = list["capo_workspaces.types.o_auth_scope.OAuthScope"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> OAuthScopes:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> OAuthScopes:
    return [item for item in data if item is not None]
