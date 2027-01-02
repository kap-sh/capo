"""Generated from Smithy shape ``com.amazonaws.entityresolution#UpdateIdMappingWorkflowOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_entityresolution.errors import DeserializationError

if TYPE_CHECKING:
    import capo_entityresolution.types.description
    import capo_entityresolution.types.entity_name
    import capo_entityresolution.types.id_mapping_incremental_run_config
    import capo_entityresolution.types.id_mapping_role_arn
    import capo_entityresolution.types.id_mapping_techniques
    import capo_entityresolution.types.id_mapping_workflow_arn
    import capo_entityresolution.types.id_mapping_workflow_input_source_config
    import capo_entityresolution.types.id_mapping_workflow_output_source_config


class UpdateIdMappingWorkflowOutput(TypedDict, closed=True):
    workflow_name: "capo_entityresolution.types.entity_name.EntityName"
    """<p>The name of the workflow.</p>"""
    workflow_arn: (
        "capo_entityresolution.types.id_mapping_workflow_arn.IdMappingWorkflowArn"
    )
    """<p>The Amazon Resource Name (ARN) of the workflow role. Entity Resolution assumes this role to access Amazon Web Services resources on your behalf.</p>"""
    description: NotRequired["capo_entityresolution.types.description.Description"]
    """<p>A description of the workflow.</p>"""
    input_source_config: "capo_entityresolution.types.id_mapping_workflow_input_source_config.IdMappingWorkflowInputSourceConfig"
    """<p>A list of <code>InputSource</code> objects, which have the fields <code>InputSourceARN</code> and <code>SchemaName</code>.</p>"""
    output_source_config: NotRequired[
        "capo_entityresolution.types.id_mapping_workflow_output_source_config.IdMappingWorkflowOutputSourceConfig"
    ]
    """<p>A list of <code>OutputSource</code> objects, each of which contains fields <code>outputS3Path</code> and <code>KMSArn</code>.</p>"""
    id_mapping_techniques: (
        "capo_entityresolution.types.id_mapping_techniques.IdMappingTechniques"
    )
    """<p>An object which defines the ID mapping technique and any additional configurations.</p>"""
    incremental_run_config: NotRequired[
        "capo_entityresolution.types.id_mapping_incremental_run_config.IdMappingIncrementalRunConfig"
    ]
    """<p> The incremental run configuration for the update ID mapping workflow output.</p>"""
    role_arn: "capo_entityresolution.types.id_mapping_role_arn.IdMappingRoleArn"
    """<p>The Amazon Resource Name (ARN) of the IAM role. Entity Resolution assumes this role to access Amazon Web Services resources on your behalf.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateIdMappingWorkflowOutput:
    out: UpdateIdMappingWorkflowOutput = {}  # type: ignore[typeddict-item]
    if data.get("workflowName") is not None:
        out["workflow_name"] = data["workflowName"]
    else:
        out["workflow_name"] = ""
    if data.get("workflowArn") is not None:
        out["workflow_arn"] = data["workflowArn"]
    else:
        out["workflow_arn"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("inputSourceConfig") is not None:
        import capo_entityresolution.types.id_mapping_workflow_input_source_config

        out["input_source_config"] = (
            capo_entityresolution.types.id_mapping_workflow_input_source_config._deserialize_json(
                data["inputSourceConfig"]
            )
        )
    else:
        out["input_source_config"] = []
    if data.get("outputSourceConfig") is not None:
        import capo_entityresolution.types.id_mapping_workflow_output_source_config

        out["output_source_config"] = (
            capo_entityresolution.types.id_mapping_workflow_output_source_config._deserialize_json(
                data["outputSourceConfig"]
            )
        )
    if data.get("idMappingTechniques") is not None:
        import capo_entityresolution.types.id_mapping_techniques

        out["id_mapping_techniques"] = (
            capo_entityresolution.types.id_mapping_techniques._deserialize_json(
                data["idMappingTechniques"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateIdMappingWorkflowOutput.id_mapping_techniques required"
        )
    if data.get("incrementalRunConfig") is not None:
        import capo_entityresolution.types.id_mapping_incremental_run_config

        out["incremental_run_config"] = (
            capo_entityresolution.types.id_mapping_incremental_run_config._deserialize_json(
                data["incrementalRunConfig"]
            )
        )
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    else:
        out["role_arn"] = ""
    return out
