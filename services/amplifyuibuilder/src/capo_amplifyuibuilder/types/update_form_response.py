"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#UpdateFormResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.form


class UpdateFormResponse(TypedDict, closed=True):
    entity: NotRequired["capo_amplifyuibuilder.types.form.Form"]
    """<p>Describes the configuration of the updated form.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateFormResponse:
    out: UpdateFormResponse = {}  # type: ignore[typeddict-item]
    if data.get("entity") is not None:
        import capo_amplifyuibuilder.types.form

        out["entity"] = capo_amplifyuibuilder.types.form._deserialize_json(
            data["entity"]
        )
    return out
