"""Generated from Smithy shape ``com.amazonaws.sagemaker#LineageMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.association_info_list
    import capo_sagemaker.types.map_string2048


class LineageMetadata(TypedDict, closed=True):
    action_arns: NotRequired["capo_sagemaker.types.map_string2048.MapString2048"]
    """<p> The Amazon Resource Name (ARN) of the lineage action. </p>"""
    artifact_arns: NotRequired["capo_sagemaker.types.map_string2048.MapString2048"]
    """<p> The Amazon Resource Name (ARN) of the lineage artifact. </p>"""
    context_arns: NotRequired["capo_sagemaker.types.map_string2048.MapString2048"]
    """<p> The Amazon Resource Name (ARN) of the lineage context. </p>"""
    associations: NotRequired[
        "capo_sagemaker.types.association_info_list.AssociationInfoList"
    ]
    """<p> The lineage associations. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LineageMetadata:
    out: LineageMetadata = {}  # type: ignore[typeddict-item]
    if data.get("ActionArns") is not None:
        import capo_sagemaker.types.map_string2048

        out["action_arns"] = (
            capo_sagemaker.types.map_string2048._deserialize_aws_json_1_1(
                data["ActionArns"]
            )
        )
    if data.get("ArtifactArns") is not None:
        import capo_sagemaker.types.map_string2048

        out["artifact_arns"] = (
            capo_sagemaker.types.map_string2048._deserialize_aws_json_1_1(
                data["ArtifactArns"]
            )
        )
    if data.get("ContextArns") is not None:
        import capo_sagemaker.types.map_string2048

        out["context_arns"] = (
            capo_sagemaker.types.map_string2048._deserialize_aws_json_1_1(
                data["ContextArns"]
            )
        )
    if data.get("Associations") is not None:
        import capo_sagemaker.types.association_info_list

        out["associations"] = (
            capo_sagemaker.types.association_info_list._deserialize_aws_json_1_1(
                data["Associations"]
            )
        )
    return out
