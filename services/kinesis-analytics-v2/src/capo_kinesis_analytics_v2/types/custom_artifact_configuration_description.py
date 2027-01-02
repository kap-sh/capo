"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#CustomArtifactConfigurationDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.artifact_type
    import capo_kinesis_analytics_v2.types.maven_reference
    import capo_kinesis_analytics_v2.types.s3_content_location


class CustomArtifactConfigurationDescription(TypedDict, closed=True):
    artifact_type: NotRequired[
        "capo_kinesis_analytics_v2.types.artifact_type.ArtifactType"
    ]
    """<p> <code>UDF</code> stands for user-defined functions. This type of artifact must be in an S3 bucket. A <code>DEPENDENCY_JAR</code> can be in either Maven or an S3 bucket.</p>"""
    s3_content_location_description: NotRequired[
        "capo_kinesis_analytics_v2.types.s3_content_location.S3ContentLocation"
    ]
    maven_reference_description: NotRequired[
        "capo_kinesis_analytics_v2.types.maven_reference.MavenReference"
    ]
    """<p>The parameters that are required to specify a Maven dependency.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CustomArtifactConfigurationDescription:
    out: CustomArtifactConfigurationDescription = {}  # type: ignore[typeddict-item]
    if data.get("ArtifactType") is not None:
        import capo_kinesis_analytics_v2.types.artifact_type

        out["artifact_type"] = (
            capo_kinesis_analytics_v2.types.artifact_type._deserialize_aws_json_1_1(
                data["ArtifactType"]
            )
        )
    if data.get("S3ContentLocationDescription") is not None:
        import capo_kinesis_analytics_v2.types.s3_content_location

        out["s3_content_location_description"] = (
            capo_kinesis_analytics_v2.types.s3_content_location._deserialize_aws_json_1_1(
                data["S3ContentLocationDescription"]
            )
        )
    if data.get("MavenReferenceDescription") is not None:
        import capo_kinesis_analytics_v2.types.maven_reference

        out["maven_reference_description"] = (
            capo_kinesis_analytics_v2.types.maven_reference._deserialize_aws_json_1_1(
                data["MavenReferenceDescription"]
            )
        )
    return out
