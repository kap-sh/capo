"""Generated from Smithy shape ``com.amazonaws.verifiedpermissions#SchemaDefinition``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_verifiedpermissions.errors import SerializationError
from capo_verifiedpermissions.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_verifiedpermissions.types.schema_json


class SchemaDefinitionCedarJsonMember(TypedDict, closed=True):
    cedarJson: "capo_verifiedpermissions.types.schema_json.SchemaJson"


SchemaDefinition: TypeAlias = SchemaDefinitionCedarJsonMember | UnknownUnionMember


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SchemaDefinition) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"SchemaDefinition: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "cedarJson" in value:
        return {"cedarJson": value["cedarJson"]}
    else:
        raise SerializationError("SchemaDefinition: no variant present")


def _redact_sensitive(value: SchemaDefinition) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "cedarJson" in value:
        out["cedarJson"] = "*** Sensitive Data Redacted ***"
    return out
