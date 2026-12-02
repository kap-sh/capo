"""Generated from Smithy shape ``com.amazonaws.apiportal#ApiPageDisplayContent``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_apiportal.errors import DeserializationError, SerializationError
from capo_apiportal.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_apiportal.types.display_content_overrides
    import capo_apiportal.types.none


class ApiPageDisplayContentNoneMember(TypedDict, closed=True):
    none: "capo_apiportal.types.none.None_"


class ApiPageDisplayContentOverridesMember(TypedDict, closed=True):
    overrides: "capo_apiportal.types.display_content_overrides.DisplayContentOverrides"


ApiPageDisplayContent: TypeAlias = (
    ApiPageDisplayContentNoneMember
    | ApiPageDisplayContentOverridesMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: ApiPageDisplayContent) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ApiPageDisplayContent: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "none" in value:
        import capo_apiportal.types.none

        return {"none": capo_apiportal.types.none.serialize_json(value["none"])}
    elif "overrides" in value:
        import capo_apiportal.types.display_content_overrides

        return {
            "overrides": capo_apiportal.types.display_content_overrides.serialize_json(
                value["overrides"]
            )
        }
    else:
        raise SerializationError("ApiPageDisplayContent: no variant present")


def deserialize_json(data: dict) -> ApiPageDisplayContent:
    if data.get("none") is not None:
        import capo_apiportal.types.none

        return {"none": capo_apiportal.types.none.deserialize_json(data["none"])}
    elif data.get("overrides") is not None:
        import capo_apiportal.types.display_content_overrides

        return {
            "overrides": capo_apiportal.types.display_content_overrides.deserialize_json(
                data["overrides"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ApiPageDisplayContent: no recognized variant key")
