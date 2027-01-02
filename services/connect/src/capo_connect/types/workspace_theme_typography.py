"""Generated from Smithy shape ``com.amazonaws.connect#WorkspaceThemeTypography``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.font_family


class WorkspaceThemeTypography(TypedDict, closed=True):
    font_family: NotRequired["capo_connect.types.font_family.FontFamily"]
    """<p>The font family configuration for text in the workspace.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: WorkspaceThemeTypography) -> dict:
    out: dict = {}
    if "font_family" in value:
        import capo_connect.types.font_family

        out["FontFamily"] = capo_connect.types.font_family._serialize_json(
            value["font_family"]
        )
    return out


def _deserialize_json(data: dict) -> WorkspaceThemeTypography:
    out: WorkspaceThemeTypography = {}  # type: ignore[typeddict-item]
    if data.get("FontFamily") is not None:
        import capo_connect.types.font_family

        out["font_family"] = capo_connect.types.font_family._deserialize_json(
            data["FontFamily"]
        )
    return out
