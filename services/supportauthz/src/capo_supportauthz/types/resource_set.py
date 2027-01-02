"""Generated from Smithy shape ``com.amazonaws.supportauthz#ResourceSet``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_supportauthz.errors import DeserializationError, SerializationError
from capo_supportauthz.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_supportauthz.types.resources


class ResourceSetAllResourcesInRegionMember(TypedDict, closed=True):
    allResourcesInRegion: "None"


class ResourceSetResourcesMember(TypedDict, closed=True):
    resources: "capo_supportauthz.types.resources.Resources"


ResourceSet: TypeAlias = (
    ResourceSetAllResourcesInRegionMember
    | ResourceSetResourcesMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceSet) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ResourceSet: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "allResourcesInRegion" in value:
        return {"allResourcesInRegion": {}}
    elif "resources" in value:
        import capo_supportauthz.types.resources

        return {
            "resources": capo_supportauthz.types.resources._serialize_json(
                value["resources"]
            )
        }
    else:
        raise SerializationError("ResourceSet: no variant present")


def _deserialize_json(data: dict) -> ResourceSet:
    if data.get("allResourcesInRegion") is not None:
        return {"allResourcesInRegion": None}
    elif data.get("resources") is not None:
        import capo_supportauthz.types.resources

        return {
            "resources": capo_supportauthz.types.resources._deserialize_json(
                data["resources"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ResourceSet: no recognized variant key")
