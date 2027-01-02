"""Generated from Smithy shape ``com.amazonaws.cloudformation#GetTemplateInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudformation.types.change_set_name_or_id
    import capo_cloudformation.types.stack_name
    import capo_cloudformation.types.template_stage


class GetTemplateInput(TypedDict, closed=True):
    stack_name: NotRequired["capo_cloudformation.types.stack_name.StackName"]
    """<p>The name or the unique stack ID that's associated with the stack, which aren't always interchangeable:</p> <ul> <li> <p>Running stacks: You can specify either the stack's name or its unique stack ID.</p> </li> <li> <p>Deleted stacks: You must specify the unique stack ID.</p> </li> </ul>"""
    change_set_name: NotRequired[
        "capo_cloudformation.types.change_set_name_or_id.ChangeSetNameOrId"
    ]
    """<p>The name or Amazon Resource Name (ARN) of a change set for which CloudFormation returns the associated template. If you specify a name, you must also specify the <code>StackName</code>.</p>"""
    template_stage: NotRequired[
        "capo_cloudformation.types.template_stage.TemplateStage"
    ]
    """<p>For templates that include transforms, the stage of the template that CloudFormation returns. To get the user-submitted template, specify <code>Original</code>. To get the template after CloudFormation has processed all transforms, specify <code>Processed</code>.</p> <p>If the template doesn't include transforms, <code>Original</code> and <code>Processed</code> return the same template. By default, CloudFormation specifies <code>Processed</code>.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: GetTemplateInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "stack_name" in value:
        pairs.append((f"{key_prefix}StackName", str(value["stack_name"])))
    if "change_set_name" in value:
        pairs.append((f"{key_prefix}ChangeSetName", str(value["change_set_name"])))
    if "template_stage" in value:
        import capo_cloudformation.types.template_stage

        capo_cloudformation.types.template_stage._serialize_query(
            value["template_stage"], pairs, f"{key_prefix}TemplateStage"
        )
