"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#UpdateThemeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.update_theme_data
    import capo_amplifyuibuilder.types.uuid


class UpdateThemeRequest(TypedDict, closed=True):
    app_id: "str"
    """<p>The unique ID for the Amplify app.</p>"""
    environment_name: "str"
    """<p>The name of the backend environment that is part of the Amplify app.</p>"""
    id: "capo_amplifyuibuilder.types.uuid.Uuid"
    """<p>The unique ID for the theme.</p>"""
    client_token: NotRequired["str"]
    """<p>The unique client token.</p>"""
    updated_theme: "capo_amplifyuibuilder.types.update_theme_data.UpdateThemeData"
    """<p>The configuration of the updated theme.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateThemeRequest) -> dict:
    out: dict = {}
    import capo_amplifyuibuilder.types.update_theme_data

    out["updatedTheme"] = capo_amplifyuibuilder.types.update_theme_data._serialize_json(
        value["updated_theme"]
    )
    return out
