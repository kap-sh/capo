"""Generated from Smithy shape ``com.amazonaws.context#SqlTableReference``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_context.errors import SerializationError
from capo_context.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_context.types.glue_table_arn


class SqlTableReferenceGlueTableArnMember(TypedDict, closed=True):
    glueTableArn: "capo_context.types.glue_table_arn.GlueTableArn"


SqlTableReference: TypeAlias = SqlTableReferenceGlueTableArnMember | UnknownUnionMember


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SqlTableReference) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"SqlTableReference: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "glueTableArn" in value:
        return {"glueTableArn": value["glueTableArn"]}
    else:
        raise SerializationError("SqlTableReference: no variant present")
