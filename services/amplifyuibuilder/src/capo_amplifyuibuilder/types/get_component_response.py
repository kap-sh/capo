"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#GetComponentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.component


class GetComponentResponse(TypedDict, closed=True):
    component: NotRequired["capo_amplifyuibuilder.types.component.Component"]
    """<p>Represents the configuration settings for the component.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetComponentResponse:
    out: GetComponentResponse = {}  # type: ignore[typeddict-item]
    if data.get("component") is not None:
        import capo_amplifyuibuilder.types.component

        out["component"] = capo_amplifyuibuilder.types.component._deserialize_json(
            data["component"]
        )
    return out
