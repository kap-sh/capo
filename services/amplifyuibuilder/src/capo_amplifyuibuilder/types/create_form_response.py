"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#CreateFormResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.form


class CreateFormResponse(TypedDict, closed=True):
    entity: NotRequired["capo_amplifyuibuilder.types.form.Form"]
    """<p>Describes the configuration of the new form.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateFormResponse:
    out: CreateFormResponse = {}  # type: ignore[typeddict-item]
    if data.get("entity") is not None:
        import capo_amplifyuibuilder.types.form

        out["entity"] = capo_amplifyuibuilder.types.form._deserialize_json(
            data["entity"]
        )
    return out
