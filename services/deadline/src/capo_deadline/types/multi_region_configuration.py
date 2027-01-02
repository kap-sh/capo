"""Generated from Smithy shape ``com.amazonaws.deadline#MultiRegionConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_deadline.errors import DeserializationError, SerializationError
from capo_deadline.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_deadline.types.region_selection_configuration


class MultiRegionConfigurationRegionSelectionMember(TypedDict, closed=True):
    regionSelection: "capo_deadline.types.region_selection_configuration.RegionSelectionConfiguration"


MultiRegionConfiguration: TypeAlias = (
    MultiRegionConfigurationRegionSelectionMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: MultiRegionConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"MultiRegionConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "regionSelection" in value:
        import capo_deadline.types.region_selection_configuration

        return {
            "regionSelection": capo_deadline.types.region_selection_configuration._serialize_json(
                value["regionSelection"]
            )
        }
    else:
        raise SerializationError("MultiRegionConfiguration: no variant present")


def _deserialize_json(data: dict) -> MultiRegionConfiguration:
    if data.get("regionSelection") is not None:
        import capo_deadline.types.region_selection_configuration

        return {
            "regionSelection": capo_deadline.types.region_selection_configuration._deserialize_json(
                data["regionSelection"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "MultiRegionConfiguration: no recognized variant key"
        )
