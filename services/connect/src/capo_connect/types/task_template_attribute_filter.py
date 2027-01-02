"""Generated from Smithy shape ``com.amazonaws.connect#TaskTemplateAttributeFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.tag_condition
    import capo_connect.types.task_template_attribute_and_condition
    import capo_connect.types.task_template_attribute_or_condition_list


class TaskTemplateAttributeFilter(TypedDict, closed=True):
    or_conditions: NotRequired[
        "capo_connect.types.task_template_attribute_or_condition_list.TaskTemplateAttributeOrConditionList"
    ]
    """<p>A list of conditions which would be applied together with an <code>OR</code> condition.</p>"""
    and_condition: NotRequired[
        "capo_connect.types.task_template_attribute_and_condition.TaskTemplateAttributeAndCondition"
    ]
    """<p>A list of conditions which would be applied together with an <code>AND</code> condition.</p>"""
    tag_condition: NotRequired["capo_connect.types.tag_condition.TagCondition"]


# --- restJson1 ser/de ---
def _serialize_json(value: TaskTemplateAttributeFilter) -> dict:
    out: dict = {}
    if "or_conditions" in value:
        import capo_connect.types.task_template_attribute_or_condition_list

        out["OrConditions"] = (
            capo_connect.types.task_template_attribute_or_condition_list._serialize_json(
                value["or_conditions"]
            )
        )
    if "and_condition" in value:
        import capo_connect.types.task_template_attribute_and_condition

        out["AndCondition"] = (
            capo_connect.types.task_template_attribute_and_condition._serialize_json(
                value["and_condition"]
            )
        )
    if "tag_condition" in value:
        import capo_connect.types.tag_condition

        out["TagCondition"] = capo_connect.types.tag_condition._serialize_json(
            value["tag_condition"]
        )
    return out
