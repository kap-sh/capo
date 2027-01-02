"""Generated from Smithy shape ``com.amazonaws.connecthealth#ManagedTemplateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connecthealth.types.managed_note_template


class ManagedTemplateResponse(TypedDict, closed=True):
    template_type: NotRequired[
        "capo_connecthealth.types.managed_note_template.ManagedNoteTemplate"
    ]
    """<p>The type of managed template used</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ManagedTemplateResponse:
    out: ManagedTemplateResponse = {}  # type: ignore[typeddict-item]
    if data.get("templateType") is not None:
        import capo_connecthealth.types.managed_note_template

        out["template_type"] = (
            capo_connecthealth.types.managed_note_template._deserialize_json(
                data["templateType"]
            )
        )
    return out
