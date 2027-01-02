"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#GetFormResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.form


class GetFormResponse(TypedDict, closed=True):
    form: NotRequired["capo_amplifyuibuilder.types.form.Form"]
    """<p>Represents the configuration settings for the form.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetFormResponse:
    out: GetFormResponse = {}  # type: ignore[typeddict-item]
    if data.get("form") is not None:
        import capo_amplifyuibuilder.types.form

        out["form"] = capo_amplifyuibuilder.types.form._deserialize_json(data["form"])
    return out
