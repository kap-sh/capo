"""Generated from Smithy shape ``com.amazonaws.omics#WorkflowParameter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.workflow_parameter_description


class WorkflowParameter(TypedDict, closed=True):
    description: NotRequired[
        "capo_omics.types.workflow_parameter_description.WorkflowParameterDescription"
    ]
    """<p>The parameter's description.</p>"""
    optional: NotRequired["bool"]
    """<p>Whether the parameter is optional.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: WorkflowParameter) -> dict:
    out: dict = {}
    if "description" in value:
        out["description"] = value["description"]
    if "optional" in value:
        out["optional"] = value["optional"]
    return out


def _deserialize_json(data: dict) -> WorkflowParameter:
    out: WorkflowParameter = {}  # type: ignore[typeddict-item]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("optional") is not None:
        out["optional"] = data["optional"]
    return out
