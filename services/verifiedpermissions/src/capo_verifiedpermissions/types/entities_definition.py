"""Generated from Smithy shape ``com.amazonaws.verifiedpermissions#EntitiesDefinition``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_verifiedpermissions.errors import SerializationError
from capo_verifiedpermissions.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_verifiedpermissions.types.cedar_json
    import capo_verifiedpermissions.types.entity_list


class EntitiesDefinitionEntityListMember(TypedDict, closed=True):
    entityList: "capo_verifiedpermissions.types.entity_list.EntityList"


class EntitiesDefinitionCedarJsonMember(TypedDict, closed=True):
    cedarJson: "capo_verifiedpermissions.types.cedar_json.CedarJson"


EntitiesDefinition: TypeAlias = (
    EntitiesDefinitionEntityListMember
    | EntitiesDefinitionCedarJsonMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: EntitiesDefinition) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"EntitiesDefinition: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "entityList" in value:
        import capo_verifiedpermissions.types.entity_list

        return {
            "entityList": capo_verifiedpermissions.types.entity_list._serialize_aws_json_1_0(
                value["entityList"]
            )
        }
    elif "cedarJson" in value:
        return {"cedarJson": value["cedarJson"]}
    else:
        raise SerializationError("EntitiesDefinition: no variant present")


def _redact_sensitive(value: EntitiesDefinition) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "entityList" in value:
        import capo_verifiedpermissions.types.entity_list

        out["entityList"] = (
            capo_verifiedpermissions.types.entity_list._redact_sensitive(
                value["entityList"]
            )
        )
    if "cedarJson" in value:
        out["cedarJson"] = "*** Sensitive Data Redacted ***"
    return out
