"""Generated from Smithy shape ``com.amazonaws.keyspaces#DeleteTypeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_keyspaces.types.keyspace_name
    import capo_keyspaces.types.type_name


class DeleteTypeRequest(TypedDict, closed=True):
    keyspace_name: "capo_keyspaces.types.keyspace_name.KeyspaceName"
    """<p> The name of the keyspace of the to be deleted type. </p>"""
    type_name: "capo_keyspaces.types.type_name.TypeName"
    """<p> The name of the type to be deleted. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DeleteTypeRequest) -> dict:
    out: dict = {}
    out["keyspaceName"] = value["keyspace_name"]
    out["typeName"] = value["type_name"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteTypeRequest) -> dict:
    out: dict = {}
    out["keyspaceName"] = value["keyspace_name"]
    out["typeName"] = value["type_name"]
    return out
