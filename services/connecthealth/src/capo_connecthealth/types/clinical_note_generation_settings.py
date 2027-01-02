"""Generated from Smithy shape ``com.amazonaws.connecthealth#ClinicalNoteGenerationSettings``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connecthealth.types.note_template_settings


class ClinicalNoteGenerationSettings(TypedDict, closed=True):
    note_template_settings: (
        "capo_connecthealth.types.note_template_settings.NoteTemplateSettings"
    )
    """<p>Settings for the note template to use</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ClinicalNoteGenerationSettings) -> dict:
    out: dict = {}
    import capo_connecthealth.types.note_template_settings

    out["noteTemplateSettings"] = (
        capo_connecthealth.types.note_template_settings._serialize_json(
            value["note_template_settings"]
        )
    )
    return out


def _redact_sensitive(value: ClinicalNoteGenerationSettings) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "note_template_settings" in value:
        import capo_connecthealth.types.note_template_settings

        out["note_template_settings"] = (
            capo_connecthealth.types.note_template_settings._redact_sensitive(
                value["note_template_settings"]
            )
        )
    return out
