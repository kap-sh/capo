"""Generated from Smithy shape ``com.amazonaws.sagemaker#UpdateActionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.action_status
    import capo_sagemaker.types.experiment_description
    import capo_sagemaker.types.experiment_entity_name
    import capo_sagemaker.types.lineage_entity_parameters
    import capo_sagemaker.types.list_lineage_entity_parameter_key


class UpdateActionRequest(TypedDict, closed=True):
    action_name: NotRequired[
        "capo_sagemaker.types.experiment_entity_name.ExperimentEntityName"
    ]
    """<p>The name of the action to update.</p>"""
    description: NotRequired[
        "capo_sagemaker.types.experiment_description.ExperimentDescription"
    ]
    """<p>The new description for the action.</p>"""
    status: NotRequired["capo_sagemaker.types.action_status.ActionStatus"]
    """<p>The new status for the action.</p>"""
    properties: NotRequired[
        "capo_sagemaker.types.lineage_entity_parameters.LineageEntityParameters"
    ]
    """<p>The new list of properties. Overwrites the current property list.</p>"""
    properties_to_remove: NotRequired[
        "capo_sagemaker.types.list_lineage_entity_parameter_key.ListLineageEntityParameterKey"
    ]
    """<p>A list of properties to remove.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateActionRequest) -> dict:
    out: dict = {}
    if "action_name" in value:
        out["ActionName"] = value["action_name"]
    if "description" in value:
        out["Description"] = value["description"]
    if "status" in value:
        import capo_sagemaker.types.action_status

        out["Status"] = capo_sagemaker.types.action_status._serialize_aws_json_1_1(
            value["status"]
        )
    if "properties" in value:
        import capo_sagemaker.types.lineage_entity_parameters

        out["Properties"] = (
            capo_sagemaker.types.lineage_entity_parameters._serialize_aws_json_1_1(
                value["properties"]
            )
        )
    if "properties_to_remove" in value:
        import capo_sagemaker.types.list_lineage_entity_parameter_key

        out["PropertiesToRemove"] = (
            capo_sagemaker.types.list_lineage_entity_parameter_key._serialize_aws_json_1_1(
                value["properties_to_remove"]
            )
        )
    return out
