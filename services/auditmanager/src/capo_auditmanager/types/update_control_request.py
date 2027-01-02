"""Generated from Smithy shape ``com.amazonaws.auditmanager#UpdateControlRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.action_plan_instructions
    import capo_auditmanager.types.action_plan_title
    import capo_auditmanager.types.control_description
    import capo_auditmanager.types.control_mapping_sources
    import capo_auditmanager.types.control_name
    import capo_auditmanager.types.testing_information
    import capo_auditmanager.types.uuid


class UpdateControlRequest(TypedDict, closed=True):
    control_id: "capo_auditmanager.types.uuid.UUID"
    """<p> The identifier for the control. </p>"""
    name: "capo_auditmanager.types.control_name.ControlName"
    """<p> The name of the updated control. </p>"""
    description: NotRequired[
        "capo_auditmanager.types.control_description.ControlDescription"
    ]
    """<p> The optional description of the control. </p>"""
    testing_information: NotRequired[
        "capo_auditmanager.types.testing_information.TestingInformation"
    ]
    """<p> The steps that you should follow to determine if the control is met. </p>"""
    action_plan_title: NotRequired[
        "capo_auditmanager.types.action_plan_title.ActionPlanTitle"
    ]
    """<p> The title of the action plan for remediating the control. </p>"""
    action_plan_instructions: NotRequired[
        "capo_auditmanager.types.action_plan_instructions.ActionPlanInstructions"
    ]
    """<p> The recommended actions to carry out if the control isn't fulfilled. </p>"""
    control_mapping_sources: (
        "capo_auditmanager.types.control_mapping_sources.ControlMappingSources"
    )
    """<p> The data mapping sources for the control. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateControlRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "testing_information" in value:
        out["testingInformation"] = value["testing_information"]
    if "action_plan_title" in value:
        out["actionPlanTitle"] = value["action_plan_title"]
    if "action_plan_instructions" in value:
        out["actionPlanInstructions"] = value["action_plan_instructions"]
    import capo_auditmanager.types.control_mapping_sources

    out["controlMappingSources"] = (
        capo_auditmanager.types.control_mapping_sources._serialize_json(
            value["control_mapping_sources"]
        )
    )
    return out


def _redact_sensitive(value: UpdateControlRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    if "testing_information" in value:
        out["testing_information"] = "*** Sensitive Data Redacted ***"
    if "action_plan_title" in value:
        out["action_plan_title"] = "*** Sensitive Data Redacted ***"
    if "action_plan_instructions" in value:
        out["action_plan_instructions"] = "*** Sensitive Data Redacted ***"
    if "control_mapping_sources" in value:
        import capo_auditmanager.types.control_mapping_sources

        out["control_mapping_sources"] = (
            capo_auditmanager.types.control_mapping_sources._redact_sensitive(
                value["control_mapping_sources"]
            )
        )
    return out
