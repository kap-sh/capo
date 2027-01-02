"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#CreateThemeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.create_theme_data


class CreateThemeRequest(TypedDict, closed=True):
    app_id: "str"
    """<p>The unique ID of the Amplify app associated with the theme.</p>"""
    environment_name: "str"
    """<p>The name of the backend environment that is a part of the Amplify app.</p>"""
    client_token: NotRequired["str"]
    """<p>The unique client token.</p>"""
    theme_to_create: "capo_amplifyuibuilder.types.create_theme_data.CreateThemeData"
    """<p>Represents the configuration of the theme to create.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateThemeRequest) -> dict:
    out: dict = {}
    import capo_amplifyuibuilder.types.create_theme_data

    out["themeToCreate"] = (
        capo_amplifyuibuilder.types.create_theme_data._serialize_json(
            value["theme_to_create"]
        )
    )
    return out
