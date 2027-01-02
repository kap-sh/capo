"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#ListEntitiesFilter``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_iottwinmaker.errors import SerializationError
from capo_iottwinmaker.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_iottwinmaker.types.component_type_id
    import capo_iottwinmaker.types.parent_entity_id
    import capo_iottwinmaker.types.string


class ListEntitiesFilterParentEntityIdMember(TypedDict, closed=True):
    parentEntityId: "capo_iottwinmaker.types.parent_entity_id.ParentEntityId"


class ListEntitiesFilterComponentTypeIdMember(TypedDict, closed=True):
    componentTypeId: "capo_iottwinmaker.types.component_type_id.ComponentTypeId"


class ListEntitiesFilterExternalIdMember(TypedDict, closed=True):
    externalId: "capo_iottwinmaker.types.string.String"


ListEntitiesFilter: TypeAlias = (
    ListEntitiesFilterParentEntityIdMember
    | ListEntitiesFilterComponentTypeIdMember
    | ListEntitiesFilterExternalIdMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: ListEntitiesFilter) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ListEntitiesFilter: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "parentEntityId" in value:
        return {"parentEntityId": value["parentEntityId"]}
    elif "componentTypeId" in value:
        return {"componentTypeId": value["componentTypeId"]}
    elif "externalId" in value:
        return {"externalId": value["externalId"]}
    else:
        raise SerializationError("ListEntitiesFilter: no variant present")
