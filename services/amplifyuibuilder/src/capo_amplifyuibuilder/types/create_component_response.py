"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#CreateComponentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.component


class CreateComponentResponse(TypedDict, closed=True):
    entity: NotRequired["capo_amplifyuibuilder.types.component.Component"]
    """<p>Describes the configuration of the new component.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateComponentResponse:
    out: CreateComponentResponse = {}  # type: ignore[typeddict-item]
    if data.get("entity") is not None:
        import capo_amplifyuibuilder.types.component

        out["entity"] = capo_amplifyuibuilder.types.component._deserialize_json(
            data["entity"]
        )
    return out
