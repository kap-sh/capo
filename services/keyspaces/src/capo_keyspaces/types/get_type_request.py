"""Generated from Smithy shape ``com.amazonaws.keyspaces#GetTypeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_keyspaces.types.keyspace_name
    import capo_keyspaces.types.type_name


class GetTypeRequest(TypedDict, closed=True):
    keyspace_name: "capo_keyspaces.types.keyspace_name.KeyspaceName"
    """<p> The name of the keyspace that contains this type. </p>"""
    type_name: "capo_keyspaces.types.type_name.TypeName"
    """<p>The formatted name of the type. For example, if the name of the type was created without double quotes, Amazon Keyspaces saved the name in lower-case characters. If the name was created in double quotes, you must use double quotes to specify the type name. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetTypeRequest) -> dict:
    out: dict = {}
    out["keyspaceName"] = value["keyspace_name"]
    out["typeName"] = value["type_name"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetTypeRequest) -> dict:
    out: dict = {}
    out["keyspaceName"] = value["keyspace_name"]
    out["typeName"] = value["type_name"]
    return out
