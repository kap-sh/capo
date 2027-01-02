"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#IotTwinMakerSourceConfigurationFilter``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_iottwinmaker.errors import DeserializationError, SerializationError
from capo_iottwinmaker.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_iottwinmaker.types.filter_by_component_type
    import capo_iottwinmaker.types.filter_by_entity


class IotTwinMakerSourceConfigurationFilterFilterByComponentTypeMember(
    TypedDict, closed=True
):
    filterByComponentType: (
        "capo_iottwinmaker.types.filter_by_component_type.FilterByComponentType"
    )


class IotTwinMakerSourceConfigurationFilterFilterByEntityMember(TypedDict, closed=True):
    filterByEntity: "capo_iottwinmaker.types.filter_by_entity.FilterByEntity"


IotTwinMakerSourceConfigurationFilter: TypeAlias = (
    IotTwinMakerSourceConfigurationFilterFilterByComponentTypeMember
    | IotTwinMakerSourceConfigurationFilterFilterByEntityMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: IotTwinMakerSourceConfigurationFilter) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"IotTwinMakerSourceConfigurationFilter: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "filterByComponentType" in value:
        import capo_iottwinmaker.types.filter_by_component_type

        return {
            "filterByComponentType": capo_iottwinmaker.types.filter_by_component_type._serialize_json(
                value["filterByComponentType"]
            )
        }
    elif "filterByEntity" in value:
        import capo_iottwinmaker.types.filter_by_entity

        return {
            "filterByEntity": capo_iottwinmaker.types.filter_by_entity._serialize_json(
                value["filterByEntity"]
            )
        }
    else:
        raise SerializationError(
            "IotTwinMakerSourceConfigurationFilter: no variant present"
        )


def _deserialize_json(data: dict) -> IotTwinMakerSourceConfigurationFilter:
    if data.get("filterByComponentType") is not None:
        import capo_iottwinmaker.types.filter_by_component_type

        return {
            "filterByComponentType": capo_iottwinmaker.types.filter_by_component_type._deserialize_json(
                data["filterByComponentType"]
            )
        }
    elif data.get("filterByEntity") is not None:
        import capo_iottwinmaker.types.filter_by_entity

        return {
            "filterByEntity": capo_iottwinmaker.types.filter_by_entity._deserialize_json(
                data["filterByEntity"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "IotTwinMakerSourceConfigurationFilter: no recognized variant key"
        )
