"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#TestTemplateActionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.test_template_action_id
    import capo_resiliencehubv2.types.test_template_action_name
    import capo_resiliencehubv2.types.test_template_action_parameters
    import capo_resiliencehubv2.types.test_template_action_start_after_list


class TestTemplateActionInput(TypedDict, closed=True):
    action_name: (
        "capo_resiliencehubv2.types.test_template_action_name.TestTemplateActionName"
    )
    """<p>A name for the action that is unique within the test template. The name can have up to 64 characters and can't contain whitespace. Other actions use this name in <code>startAfter</code>.</p>"""
    action_id: "capo_resiliencehubv2.types.test_template_action_id.TestTemplateActionId"
    """<p>The identifier of the AWS Fault Injection Service (FIS) action to run, for example <code>aws:ec2:stop-instances</code>.</p>"""
    parameters: NotRequired[
        "capo_resiliencehubv2.types.test_template_action_parameters.TestTemplateActionParameters"
    ]
    """<p>The parameters of the FIS action, as key-value pairs.</p>"""
    start_after: NotRequired[
        "capo_resiliencehubv2.types.test_template_action_start_after_list.TestTemplateActionStartAfterList"
    ]
    """<p>The names of the actions in the same test template that must finish before this action starts. You can specify up to 9 unique action names, and the actions can't form a loop. If you don't specify any, the action starts when the test run starts.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: TestTemplateActionInput) -> dict:
    out: dict = {}
    out["actionName"] = value["action_name"]
    out["actionId"] = value["action_id"]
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


def deserialize_json(data: dict) -> TestTemplateActionInput:
    out: TestTemplateActionInput = {}  # type: ignore[typeddict-item]
    if data.get("actionName") is not None:
        out["action_name"] = data["actionName"]
    else:
        out["action_name"] = ""
    if data.get("actionId") is not None:
        out["action_id"] = data["actionId"]
    else:
        out["action_id"] = ""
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
