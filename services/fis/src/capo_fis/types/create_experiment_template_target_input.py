"""Generated from Smithy shape ``com.amazonaws.fis#CreateExperimentTemplateTargetInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.experiment_template_target_filter_input_list
    import capo_fis.types.experiment_template_target_parameter_map
    import capo_fis.types.experiment_template_target_selection_mode
    import capo_fis.types.resource_arn_list
    import capo_fis.types.tag_map
    import capo_fis.types.target_resource_type_id


class CreateExperimentTemplateTargetInput(TypedDict, closed=True):
    resource_type: "capo_fis.types.target_resource_type_id.TargetResourceTypeId"
    """<p>The resource type. The resource type must be supported for the specified action.</p>"""
    resource_arns: NotRequired["capo_fis.types.resource_arn_list.ResourceArnList"]
    """<p>The Amazon Resource Names (ARNs) of the resources.</p>"""
    resource_tags: NotRequired["capo_fis.types.tag_map.TagMap"]
    """<p>The tags for the target resources.</p>"""
    filters: NotRequired[
        "capo_fis.types.experiment_template_target_filter_input_list.ExperimentTemplateTargetFilterInputList"
    ]
    """<p>The filters to apply to identify target resources using specific attributes.</p>"""
    selection_mode: "capo_fis.types.experiment_template_target_selection_mode.ExperimentTemplateTargetSelectionMode"
    """<p>Scopes the identified resources to a specific count of the resources at random, or a percentage of the resources. All identified resources are included in the target.</p> <ul> <li> <p>ALL - Run the action on all identified targets. This is the default.</p> </li> <li> <p>COUNT(n) - Run the action on the specified number of targets, chosen from the identified targets at random. For example, COUNT(1) selects one of the targets.</p> </li> <li> <p>PERCENT(n) - Run the action on the specified percentage of targets, chosen from the identified targets at random. For example, PERCENT(25) selects 25% of the targets.</p> </li> </ul>"""
    parameters: NotRequired[
        "capo_fis.types.experiment_template_target_parameter_map.ExperimentTemplateTargetParameterMap"
    ]
    """<p>The resource type parameters.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateExperimentTemplateTargetInput) -> dict:
    out: dict = {}
    out["resourceType"] = value["resource_type"]
    if "resource_arns" in value:
        import capo_fis.types.resource_arn_list

        out["resourceArns"] = capo_fis.types.resource_arn_list._serialize_json(
            value["resource_arns"]
        )
    if "resource_tags" in value:
        import capo_fis.types.tag_map

        out["resourceTags"] = capo_fis.types.tag_map._serialize_json(
            value["resource_tags"]
        )
    if "filters" in value:
        import capo_fis.types.experiment_template_target_filter_input_list

        out["filters"] = (
            capo_fis.types.experiment_template_target_filter_input_list._serialize_json(
                value["filters"]
            )
        )
    out["selectionMode"] = value["selection_mode"]
    if "parameters" in value:
        import capo_fis.types.experiment_template_target_parameter_map

        out["parameters"] = (
            capo_fis.types.experiment_template_target_parameter_map._serialize_json(
                value["parameters"]
            )
        )
    return out
