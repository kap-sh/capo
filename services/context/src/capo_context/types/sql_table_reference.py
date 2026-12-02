"""Generated from Smithy shape ``com.amazonaws.context#SqlTableReference``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_context.errors import DeserializationError, SerializationError
from capo_context.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_context.types.glue_table_arn


class SqlTableReferenceGlueTableArnMember(TypedDict, closed=True):
    glueTableArn: "capo_context.types.glue_table_arn.GlueTableArn"


SqlTableReference: TypeAlias = SqlTableReferenceGlueTableArnMember | UnknownUnionMember


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SqlTableReference) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"SqlTableReference: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "glueTableArn" in value:
        return {"glueTableArn": value["glueTableArn"]}
    else:
        raise SerializationError("SqlTableReference: no variant present")


def deserialize_cbor(data: dict) -> SqlTableReference:
    if data.get("glueTableArn") is not None:
        return {"glueTableArn": data["glueTableArn"]}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("SqlTableReference: no recognized variant key")
