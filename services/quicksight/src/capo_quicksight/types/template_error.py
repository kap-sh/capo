"""Generated from Smithy shape ``com.amazonaws.quicksight#TemplateError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.entity_list
    import capo_quicksight.types.non_empty_string
    import capo_quicksight.types.template_error_type


class TemplateError(TypedDict, closed=True):
    type: NotRequired["capo_quicksight.types.template_error_type.TemplateErrorType"]
    """<p>Type of error.</p>"""
    message: NotRequired["capo_quicksight.types.non_empty_string.NonEmptyString"]
    """<p>Description of the error type.</p>"""
    violated_entities: NotRequired["capo_quicksight.types.entity_list.EntityList"]
    """<p>An error path that shows which entities caused the template error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TemplateError:
    out: TemplateError = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_quicksight.types.template_error_type

        out["type"] = capo_quicksight.types.template_error_type._deserialize_json(
            data["Type"]
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("ViolatedEntities") is not None:
        import capo_quicksight.types.entity_list

        out["violated_entities"] = capo_quicksight.types.entity_list._deserialize_json(
            data["ViolatedEntities"]
        )
    return out
