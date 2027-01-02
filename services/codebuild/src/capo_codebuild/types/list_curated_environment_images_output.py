"""Generated from Smithy shape ``com.amazonaws.codebuild#ListCuratedEnvironmentImagesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codebuild.types.environment_platforms


class ListCuratedEnvironmentImagesOutput(TypedDict, closed=True):
    platforms: NotRequired[
        "capo_codebuild.types.environment_platforms.EnvironmentPlatforms"
    ]
    """<p>Information about supported platforms for Docker images that are managed by CodeBuild.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListCuratedEnvironmentImagesOutput:
    out: ListCuratedEnvironmentImagesOutput = {}  # type: ignore[typeddict-item]
    if data.get("platforms") is not None:
        import capo_codebuild.types.environment_platforms

        out["platforms"] = (
            capo_codebuild.types.environment_platforms._deserialize_aws_json_1_1(
                data["platforms"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListCuratedEnvironmentImagesOutput:
    out: ListCuratedEnvironmentImagesOutput = {}  # type: ignore[typeddict-item]
    if data.get("platforms") is not None:
        import capo_codebuild.types.environment_platforms

        out["platforms"] = capo_codebuild.types.environment_platforms._deserialize_cbor(
            data["platforms"]
        )
    return out
