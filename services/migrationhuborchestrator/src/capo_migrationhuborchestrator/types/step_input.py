"""Generated from Smithy shape ``com.amazonaws.migrationhuborchestrator#StepInput``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_migrationhuborchestrator.errors import (
    DeserializationError,
    SerializationError,
)
from capo_migrationhuborchestrator.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_migrationhuborchestrator.types.string_list
    import capo_migrationhuborchestrator.types.string_map
    import capo_migrationhuborchestrator.types.string_value


class StepInputIntegerValueMember(TypedDict, closed=True):
    integerValue: "int"


class StepInputStringValueMember(TypedDict, closed=True):
    stringValue: "capo_migrationhuborchestrator.types.string_value.StringValue"


class StepInputListOfStringsValueMember(TypedDict, closed=True):
    listOfStringsValue: "capo_migrationhuborchestrator.types.string_list.StringList"


class StepInputMapOfStringValueMember(TypedDict, closed=True):
    mapOfStringValue: "capo_migrationhuborchestrator.types.string_map.StringMap"


StepInput: TypeAlias = (
    StepInputIntegerValueMember
    | StepInputStringValueMember
    | StepInputListOfStringsValueMember
    | StepInputMapOfStringValueMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: StepInput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"StepInput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "integerValue" in value:
        return {"integerValue": value["integerValue"]}
    elif "stringValue" in value:
        return {"stringValue": value["stringValue"]}
    elif "listOfStringsValue" in value:
        import capo_migrationhuborchestrator.types.string_list

        return {
            "listOfStringsValue": capo_migrationhuborchestrator.types.string_list._serialize_json(
                value["listOfStringsValue"]
            )
        }
    elif "mapOfStringValue" in value:
        import capo_migrationhuborchestrator.types.string_map

        return {
            "mapOfStringValue": capo_migrationhuborchestrator.types.string_map._serialize_json(
                value["mapOfStringValue"]
            )
        }
    else:
        raise SerializationError("StepInput: no variant present")


def _deserialize_json(data: dict) -> StepInput:
    if data.get("integerValue") is not None:
        return {"integerValue": data["integerValue"]}
    elif data.get("stringValue") is not None:
        return {"stringValue": data["stringValue"]}
    elif data.get("listOfStringsValue") is not None:
        import capo_migrationhuborchestrator.types.string_list

        return {
            "listOfStringsValue": capo_migrationhuborchestrator.types.string_list._deserialize_json(
                data["listOfStringsValue"]
            )
        }
    elif data.get("mapOfStringValue") is not None:
        import capo_migrationhuborchestrator.types.string_map

        return {
            "mapOfStringValue": capo_migrationhuborchestrator.types.string_map._deserialize_json(
                data["mapOfStringValue"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("StepInput: no recognized variant key")
