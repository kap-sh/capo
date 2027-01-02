"""Generated from Smithy shape ``com.amazonaws.connectcases#Section``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_connectcases.errors import DeserializationError, SerializationError
from capo_connectcases.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_connectcases.types.field_group


class SectionFieldGroupMember(TypedDict, closed=True):
    fieldGroup: "capo_connectcases.types.field_group.FieldGroup"


Section: TypeAlias = SectionFieldGroupMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: Section) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"Section: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "fieldGroup" in value:
        import capo_connectcases.types.field_group

        return {
            "fieldGroup": capo_connectcases.types.field_group._serialize_json(
                value["fieldGroup"]
            )
        }
    else:
        raise SerializationError("Section: no variant present")


def _deserialize_json(data: dict) -> Section:
    if data.get("fieldGroup") is not None:
        import capo_connectcases.types.field_group

        return {
            "fieldGroup": capo_connectcases.types.field_group._deserialize_json(
                data["fieldGroup"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("Section: no recognized variant key")
