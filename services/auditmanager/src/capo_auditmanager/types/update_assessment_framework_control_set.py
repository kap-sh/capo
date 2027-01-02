"""Generated from Smithy shape ``com.amazonaws.auditmanager#UpdateAssessmentFrameworkControlSet``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.control_set_name
    import capo_auditmanager.types.create_assessment_framework_controls


class UpdateAssessmentFrameworkControlSet(TypedDict, closed=True):
    id: NotRequired["capo_auditmanager.types.control_set_name.ControlSetName"]
    """<p> The unique identifier for the control set. </p>"""
    name: "capo_auditmanager.types.control_set_name.ControlSetName"
    """<p> The name of the control set. </p>"""
    controls: "capo_auditmanager.types.create_assessment_framework_controls.CreateAssessmentFrameworkControls"
    """<p> The list of controls that are contained within the control set. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateAssessmentFrameworkControlSet) -> dict:
    out: dict = {}
    if "id" in value:
        out["id"] = value["id"]
    out["name"] = value["name"]
    import capo_auditmanager.types.create_assessment_framework_controls

    out["controls"] = (
        capo_auditmanager.types.create_assessment_framework_controls._serialize_json(
            value["controls"]
        )
    )
    return out
