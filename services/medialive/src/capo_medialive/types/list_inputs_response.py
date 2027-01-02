"""Generated from Smithy shape ``com.amazonaws.medialive#ListInputsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_input
    import capo_medialive.types.__string


class ListInputsResponse(TypedDict, closed=True):
    inputs: NotRequired["capo_medialive.types.__list_of_input.__listOfInput"]
    next_token: NotRequired["capo_medialive.types.__string.__string"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListInputsResponse:
    out: ListInputsResponse = {}  # type: ignore[typeddict-item]
    if data.get("inputs") is not None:
        import capo_medialive.types.__list_of_input

        out["inputs"] = capo_medialive.types.__list_of_input._deserialize_json(
            data["inputs"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
