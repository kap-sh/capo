"""Generated from Smithy shape ``com.amazonaws.medialive#UpdateInputResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.input


class UpdateInputResponse(TypedDict, closed=True):
    input: NotRequired["capo_medialive.types.input.Input"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateInputResponse:
    out: UpdateInputResponse = {}  # type: ignore[typeddict-item]
    if data.get("input") is not None:
        import capo_medialive.types.input

        out["input"] = capo_medialive.types.input._deserialize_json(data["input"])
    return out
