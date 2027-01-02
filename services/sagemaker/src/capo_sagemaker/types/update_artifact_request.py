"""Generated from Smithy shape ``com.amazonaws.sagemaker#UpdateArtifactRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.artifact_arn
    import capo_sagemaker.types.artifact_properties
    import capo_sagemaker.types.experiment_entity_name
    import capo_sagemaker.types.list_lineage_entity_parameter_key


class UpdateArtifactRequest(TypedDict, closed=True):
    artifact_arn: NotRequired["capo_sagemaker.types.artifact_arn.ArtifactArn"]
    """<p>The Amazon Resource Name (ARN) of the artifact to update.</p>"""
    artifact_name: NotRequired[
        "capo_sagemaker.types.experiment_entity_name.ExperimentEntityName"
    ]
    """<p>The new name for the artifact.</p>"""
    properties: NotRequired[
        "capo_sagemaker.types.artifact_properties.ArtifactProperties"
    ]
    """<p>The new list of properties. Overwrites the current property list.</p>"""
    properties_to_remove: NotRequired[
        "capo_sagemaker.types.list_lineage_entity_parameter_key.ListLineageEntityParameterKey"
    ]
    """<p>A list of properties to remove.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateArtifactRequest) -> dict:
    out: dict = {}
    if "artifact_arn" in value:
        out["ArtifactArn"] = value["artifact_arn"]
    if "artifact_name" in value:
        out["ArtifactName"] = value["artifact_name"]
    if "properties" in value:
        import capo_sagemaker.types.artifact_properties

        out["Properties"] = (
            capo_sagemaker.types.artifact_properties._serialize_aws_json_1_1(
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
