"""Generated from Smithy shape ``com.amazonaws.cloudextensions#Conflict``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_cloudextensions.errors import DeserializationError, SerializationError
from capo_cloudextensions.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cloudextensions.types.dependency_state_conflict
    import capo_cloudextensions.types.duplicate_value_conflict
    import capo_cloudextensions.types.resource_state_conflict


class ConflictDuplicateValueMember(TypedDict, closed=True):
    duplicateValue: (
        "capo_cloudextensions.types.duplicate_value_conflict.DuplicateValueConflict"
    )


class ConflictResourceStateMember(TypedDict, closed=True):
    resourceState: (
        "capo_cloudextensions.types.resource_state_conflict.ResourceStateConflict"
    )


class ConflictDependencyStateMember(TypedDict, closed=True):
    dependencyState: (
        "capo_cloudextensions.types.dependency_state_conflict.DependencyStateConflict"
    )


Conflict: TypeAlias = (
    ConflictDuplicateValueMember
    | ConflictResourceStateMember
    | ConflictDependencyStateMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: Conflict) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"Conflict: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "duplicateValue" in value:
        import capo_cloudextensions.types.duplicate_value_conflict

        return {
            "duplicateValue": capo_cloudextensions.types.duplicate_value_conflict.serialize_json(
                value["duplicateValue"]
            )
        }
    elif "resourceState" in value:
        import capo_cloudextensions.types.resource_state_conflict

        return {
            "resourceState": capo_cloudextensions.types.resource_state_conflict.serialize_json(
                value["resourceState"]
            )
        }
    elif "dependencyState" in value:
        import capo_cloudextensions.types.dependency_state_conflict

        return {
            "dependencyState": capo_cloudextensions.types.dependency_state_conflict.serialize_json(
                value["dependencyState"]
            )
        }
    else:
        raise SerializationError("Conflict: no variant present")


def deserialize_json(data: dict) -> Conflict:
    if data.get("duplicateValue") is not None:
        import capo_cloudextensions.types.duplicate_value_conflict

        return {
            "duplicateValue": capo_cloudextensions.types.duplicate_value_conflict.deserialize_json(
                data["duplicateValue"]
            )
        }
    elif data.get("resourceState") is not None:
        import capo_cloudextensions.types.resource_state_conflict

        return {
            "resourceState": capo_cloudextensions.types.resource_state_conflict.deserialize_json(
                data["resourceState"]
            )
        }
    elif data.get("dependencyState") is not None:
        import capo_cloudextensions.types.dependency_state_conflict

        return {
            "dependencyState": capo_cloudextensions.types.dependency_state_conflict.deserialize_json(
                data["dependencyState"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("Conflict: no recognized variant key")
