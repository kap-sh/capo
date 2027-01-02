"""Generated from Smithy shape ``com.amazonaws.sagemaker#ArtifactSourceType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.artifact_source_id_type
    import capo_sagemaker.types.string256


class ArtifactSourceType(TypedDict, closed=True):
    source_id_type: NotRequired[
        "capo_sagemaker.types.artifact_source_id_type.ArtifactSourceIdType"
    ]
    """<p>The type of ID.</p>"""
    value: NotRequired["capo_sagemaker.types.string256.String256"]
    """<p>The ID.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ArtifactSourceType) -> dict:
    out: dict = {}
    if "source_id_type" in value:
        import capo_sagemaker.types.artifact_source_id_type

        out["SourceIdType"] = (
            capo_sagemaker.types.artifact_source_id_type._serialize_aws_json_1_1(
                value["source_id_type"]
            )
        )
    if "value" in value:
        out["Value"] = value["value"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> ArtifactSourceType:
    out: ArtifactSourceType = {}  # type: ignore[typeddict-item]
    if data.get("SourceIdType") is not None:
        import capo_sagemaker.types.artifact_source_id_type

        out["source_id_type"] = (
            capo_sagemaker.types.artifact_source_id_type._deserialize_aws_json_1_1(
                data["SourceIdType"]
            )
        )
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out
