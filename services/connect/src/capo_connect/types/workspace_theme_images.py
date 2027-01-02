"""Generated from Smithy shape ``com.amazonaws.connect#WorkspaceThemeImages``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.images_logo


class WorkspaceThemeImages(TypedDict, closed=True):
    logo: NotRequired["capo_connect.types.images_logo.ImagesLogo"]
    """<p>The logo images used in the workspace.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: WorkspaceThemeImages) -> dict:
    out: dict = {}
    if "logo" in value:
        import capo_connect.types.images_logo

        out["Logo"] = capo_connect.types.images_logo._serialize_json(value["logo"])
    return out


def _deserialize_json(data: dict) -> WorkspaceThemeImages:
    out: WorkspaceThemeImages = {}  # type: ignore[typeddict-item]
    if data.get("Logo") is not None:
        import capo_connect.types.images_logo

        out["logo"] = capo_connect.types.images_logo._deserialize_json(data["Logo"])
    return out
