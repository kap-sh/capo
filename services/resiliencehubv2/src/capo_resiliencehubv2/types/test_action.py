"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#TestAction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.test_template_action_name
    import capo_resiliencehubv2.types.test_template_action_parameters
    import capo_resiliencehubv2.types.test_template_action_start_after_list


class TestAction(TypedDict, closed=True):
    action_id: "str"
    """<p>The identifier of the fault action.</p>"""
    description: NotRequired["str"]
    """<p>A description of the fault action.</p>"""
    resource_type: "str"
    """<p>The resource type that the action targets.</p>"""
    action_name: NotRequired[
        "capo_resiliencehubv2.types.test_template_action_name.TestTemplateActionName"
    ]
    """<p>The name of the action within the test template. Present for custom test templates only.</p>"""
    parameters: NotRequired[
        "capo_resiliencehubv2.types.test_template_action_parameters.TestTemplateActionParameters"
    ]
    """<p>The parameters of the FIS action. Present for custom test templates only.</p>"""
    start_after: NotRequired[
        "capo_resiliencehubv2.types.test_template_action_start_after_list.TestTemplateActionStartAfterList"
    ]
    """<p>The names of the actions in the same test template that must finish before this action starts.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: TestAction) -> dict:
    out: dict = {}
    out["actionId"] = value["action_id"]
    if "description" in value:
        out["description"] = value["description"]
    out["resourceType"] = value["resource_type"]
    if "action_name" in value:
        out["actionName"] = value["action_name"]
    if "parameters" in value:
        import capo_resiliencehubv2.types.test_template_action_parameters

        out["parameters"] = (
            capo_resiliencehubv2.types.test_template_action_parameters.serialize_json(
                value["parameters"]
            )
        )
    if "start_after" in value:
        import capo_resiliencehubv2.types.test_template_action_start_after_list

        out["startAfter"] = (
            capo_resiliencehubv2.types.test_template_action_start_after_list.serialize_json(
                value["start_after"]
            )
        )
    return out


def deserialize_json(data: dict) -> TestAction:
    out: TestAction = {}  # type: ignore[typeddict-item]
    if data.get("actionId") is not None:
        out["action_id"] = data["actionId"]
    else:
        out["action_id"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("resourceType") is not None:
        out["resource_type"] = data["resourceType"]
    else:
        out["resource_type"] = ""
    if data.get("actionName") is not None:
        out["action_name"] = data["actionName"]
    if data.get("parameters") is not None:
        import capo_resiliencehubv2.types.test_template_action_parameters

        out["parameters"] = (
            capo_resiliencehubv2.types.test_template_action_parameters.deserialize_json(
                data["parameters"]
            )
        )
    if data.get("startAfter") is not None:
        import capo_resiliencehubv2.types.test_template_action_start_after_list

        out["start_after"] = (
            capo_resiliencehubv2.types.test_template_action_start_after_list.deserialize_json(
                data["startAfter"]
            )
        )
    return out
