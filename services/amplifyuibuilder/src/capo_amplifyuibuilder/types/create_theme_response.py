"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#CreateThemeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.theme


class CreateThemeResponse(TypedDict, closed=True):
    entity: NotRequired["capo_amplifyuibuilder.types.theme.Theme"]
    """<p>Describes the configuration of the new theme.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateThemeResponse:
    out: CreateThemeResponse = {}  # type: ignore[typeddict-item]
    if data.get("entity") is not None:
        import capo_amplifyuibuilder.types.theme

        out["entity"] = capo_amplifyuibuilder.types.theme._deserialize_json(
            data["entity"]
        )
    return out
