"""Generated from Smithy shape ``com.amazonaws.connect#WorkspaceTheme``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.workspace_theme_config


class WorkspaceTheme(TypedDict, closed=True):
    light: NotRequired["capo_connect.types.workspace_theme_config.WorkspaceThemeConfig"]
    """<p>The theme configuration for light mode.</p>"""
    dark: NotRequired["capo_connect.types.workspace_theme_config.WorkspaceThemeConfig"]
    """<p>The theme configuration for dark mode.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: WorkspaceTheme) -> dict:
    out: dict = {}
    if "light" in value:
        import capo_connect.types.workspace_theme_config

        out["Light"] = capo_connect.types.workspace_theme_config._serialize_json(
            value["light"]
        )
    if "dark" in value:
        import capo_connect.types.workspace_theme_config

        out["Dark"] = capo_connect.types.workspace_theme_config._serialize_json(
            value["dark"]
        )
    return out


def _deserialize_json(data: dict) -> WorkspaceTheme:
    out: WorkspaceTheme = {}  # type: ignore[typeddict-item]
    if data.get("Light") is not None:
        import capo_connect.types.workspace_theme_config

        out["light"] = capo_connect.types.workspace_theme_config._deserialize_json(
            data["Light"]
        )
    if data.get("Dark") is not None:
        import capo_connect.types.workspace_theme_config

        out["dark"] = capo_connect.types.workspace_theme_config._deserialize_json(
            data["Dark"]
        )
    return out
