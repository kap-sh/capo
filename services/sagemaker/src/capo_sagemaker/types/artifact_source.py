"""Generated from Smithy shape ``com.amazonaws.sagemaker#ArtifactSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.artifact_source_types
    import capo_sagemaker.types.source_uri


class ArtifactSource(TypedDict, closed=True):
    source_uri: NotRequired["capo_sagemaker.types.source_uri.SourceUri"]
    """<p>The URI of the source.</p>"""
    source_types: NotRequired[
        "capo_sagemaker.types.artifact_source_types.ArtifactSourceTypes"
    ]
    """<p>A list of source types.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ArtifactSource) -> dict:
    out: dict = {}
    if "source_uri" in value:
        out["SourceUri"] = value["source_uri"]
    if "source_types" in value:
        import capo_sagemaker.types.artifact_source_types

        out["SourceTypes"] = (
            capo_sagemaker.types.artifact_source_types._serialize_aws_json_1_1(
                value["source_types"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> ArtifactSource:
    out: ArtifactSource = {}  # type: ignore[typeddict-item]
    if data.get("SourceUri") is not None:
        out["source_uri"] = data["SourceUri"]
    if data.get("SourceTypes") is not None:
        import capo_sagemaker.types.artifact_source_types

        out["source_types"] = (
            capo_sagemaker.types.artifact_source_types._deserialize_aws_json_1_1(
                data["SourceTypes"]
            )
        )
    return out
