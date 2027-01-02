"""Generated from Smithy shape ``com.amazonaws.connectcases#LayoutContent``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_connectcases.errors import DeserializationError, SerializationError
from capo_connectcases.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_connectcases.types.basic_layout


class LayoutContentBasicMember(TypedDict, closed=True):
    basic: "capo_connectcases.types.basic_layout.BasicLayout"


LayoutContent: TypeAlias = LayoutContentBasicMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: LayoutContent) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"LayoutContent: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "basic" in value:
        import capo_connectcases.types.basic_layout

        return {
            "basic": capo_connectcases.types.basic_layout._serialize_json(
                value["basic"]
            )
        }
    else:
        raise SerializationError("LayoutContent: no variant present")


def _deserialize_json(data: dict) -> LayoutContent:
    if data.get("basic") is not None:
        import capo_connectcases.types.basic_layout

        return {
            "basic": capo_connectcases.types.basic_layout._deserialize_json(
                data["basic"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("LayoutContent: no recognized variant key")
