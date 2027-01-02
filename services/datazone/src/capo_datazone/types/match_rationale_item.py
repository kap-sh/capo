"""Generated from Smithy shape ``com.amazonaws.datazone#MatchRationaleItem``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_datazone.errors import DeserializationError
from capo_datazone.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_datazone.types.text_matches


class MatchRationaleItemTextMatchesMember(TypedDict, closed=True):
    textMatches: "capo_datazone.types.text_matches.TextMatches"


MatchRationaleItem: TypeAlias = MatchRationaleItemTextMatchesMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MatchRationaleItem:
    if data.get("textMatches") is not None:
        import capo_datazone.types.text_matches

        return {
            "textMatches": capo_datazone.types.text_matches._deserialize_json(
                data["textMatches"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("MatchRationaleItem: no recognized variant key")
