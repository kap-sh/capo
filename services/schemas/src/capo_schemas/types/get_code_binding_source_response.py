"""Generated from Smithy shape ``com.amazonaws.schemas#GetCodeBindingSourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_schemas.types.body


class GetCodeBindingSourceResponse(TypedDict, closed=True):
    body: NotRequired["capo_schemas.types.body.Body"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetCodeBindingSourceResponse:
    out: GetCodeBindingSourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("Body") is not None:
        import capo_schemas.types.body

        out["body"] = capo_schemas.types.body._deserialize_json(data["Body"])
    return out
