"""Generated from Smithy shape ``com.amazonaws.connectcases#TagFilter``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_connectcases.errors import SerializationError
from capo_connectcases.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_connectcases.types.tag_value


class TagFilterEqualToMember(TypedDict, closed=True):
    equalTo: "capo_connectcases.types.tag_value.TagValue"


TagFilter: TypeAlias = TagFilterEqualToMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: TagFilter) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"TagFilter: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "equalTo" in value:
        import capo_connectcases.types.tag_value

        return {
            "equalTo": capo_connectcases.types.tag_value._serialize_json(
                value["equalTo"]
            )
        }
    else:
        raise SerializationError("TagFilter: no variant present")
