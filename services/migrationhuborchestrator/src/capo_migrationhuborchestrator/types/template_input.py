"""Generated from Smithy shape ``com.amazonaws.migrationhuborchestrator#TemplateInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhuborchestrator.types.data_type
    import capo_migrationhuborchestrator.types.template_input_name


class TemplateInput(TypedDict, closed=True):
    input_name: NotRequired[
        "capo_migrationhuborchestrator.types.template_input_name.TemplateInputName"
    ]
    """<p>The name of the template.</p>"""
    data_type: NotRequired["capo_migrationhuborchestrator.types.data_type.DataType"]
    """<p>The data type of the template input.</p>"""
    required: NotRequired["bool"]
    """<p>Determine if an input is required from the template.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TemplateInput:
    out: TemplateInput = {}  # type: ignore[typeddict-item]
    if data.get("inputName") is not None:
        out["input_name"] = data["inputName"]
    if data.get("dataType") is not None:
        out["data_type"] = data["dataType"]
    if data.get("required") is not None:
        out["required"] = data["required"]
    return out
