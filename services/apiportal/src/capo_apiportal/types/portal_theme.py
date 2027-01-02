"""Generated from Smithy shape ``com.amazonaws.apiportal#PortalTheme``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_apiportal.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_apiportal.types.custom_colors


class PortalTheme(TypedDict, closed=True):
    custom_colors: "capo_apiportal.types.custom_colors.CustomColors"
    """The colors used in the portal."""
    logo_uploaded_at: NotRequired["datetime.datetime"]
    """When the portal logo was last uploaded. Absent if the portal has no logo."""


# --- restJson1 ser/de ---
def _serialize_json(value: PortalTheme) -> dict:
    out: dict = {}
    import capo_apiportal.types.custom_colors

    out["customColors"] = capo_apiportal.types.custom_colors._serialize_json(
        value["custom_colors"]
    )
    if "logo_uploaded_at" in value:
        import capo_apiportal.types._prelude.timestamp

        out["logoUploadedAt"] = capo_apiportal.types._prelude.timestamp._serialize_json(
            value["logo_uploaded_at"]
        )
    return out


def _deserialize_json(data: dict) -> PortalTheme:
    out: PortalTheme = {}  # type: ignore[typeddict-item]
    if data.get("customColors") is not None:
        import capo_apiportal.types.custom_colors

        out["custom_colors"] = capo_apiportal.types.custom_colors._deserialize_json(
            data["customColors"]
        )
    else:
        raise DeserializationError("PortalTheme.custom_colors required")
    if data.get("logoUploadedAt") is not None:
        import capo_apiportal.types._prelude.timestamp

        out["logo_uploaded_at"] = (
            capo_apiportal.types._prelude.timestamp._deserialize_json(
                data["logoUploadedAt"]
            )
        )
    return out
