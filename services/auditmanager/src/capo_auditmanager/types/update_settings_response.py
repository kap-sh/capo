"""Generated from Smithy shape ``com.amazonaws.auditmanager#UpdateSettingsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.settings


class UpdateSettingsResponse(TypedDict, closed=True):
    settings: NotRequired["capo_auditmanager.types.settings.Settings"]
    """<p> The current list of settings. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateSettingsResponse:
    out: UpdateSettingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("settings") is not None:
        import capo_auditmanager.types.settings

        out["settings"] = capo_auditmanager.types.settings._deserialize_json(
            data["settings"]
        )
    return out


def _redact_sensitive(value: UpdateSettingsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "settings" in value:
        import capo_auditmanager.types.settings

        out["settings"] = capo_auditmanager.types.settings._redact_sensitive(
            value["settings"]
        )
    return out
