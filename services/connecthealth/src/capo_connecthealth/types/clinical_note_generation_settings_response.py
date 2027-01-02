"""Generated from Smithy shape ``com.amazonaws.connecthealth#ClinicalNoteGenerationSettingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connecthealth.types.note_template_settings_response


class ClinicalNoteGenerationSettingsResponse(TypedDict, closed=True):
    note_template_settings: NotRequired[
        "capo_connecthealth.types.note_template_settings_response.NoteTemplateSettingsResponse"
    ]
    """<p>Settings for the note template used</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ClinicalNoteGenerationSettingsResponse:
    out: ClinicalNoteGenerationSettingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("noteTemplateSettings") is not None:
        import capo_connecthealth.types.note_template_settings_response

        out["note_template_settings"] = (
            capo_connecthealth.types.note_template_settings_response._deserialize_json(
                data["noteTemplateSettings"]
            )
        )
    return out
