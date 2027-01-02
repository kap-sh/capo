"""Generated from Smithy shape ``com.amazonaws.datazone#AdditionalAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.form_name_list


class AdditionalAttributes(TypedDict, closed=True):
    form_names: NotRequired["capo_datazone.types.form_name_list.FormNameList"]
    """<p>Names of forms on the query entity that can be requested in the response.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AdditionalAttributes) -> dict:
    out: dict = {}
    if "form_names" in value:
        import capo_datazone.types.form_name_list

        out["formNames"] = capo_datazone.types.form_name_list._serialize_json(
            value["form_names"]
        )
    return out
