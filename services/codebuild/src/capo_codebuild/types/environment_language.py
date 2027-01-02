"""Generated from Smithy shape ``com.amazonaws.codebuild#EnvironmentLanguage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codebuild.types.environment_images
    import capo_codebuild.types.language_type


class EnvironmentLanguage(TypedDict, closed=True):
    language: NotRequired["capo_codebuild.types.language_type.LanguageType"]
    """<p>The programming language for the Docker images.</p>"""
    images: NotRequired["capo_codebuild.types.environment_images.EnvironmentImages"]
    """<p>The list of Docker images that are related by the specified programming language.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EnvironmentLanguage:
    out: EnvironmentLanguage = {}  # type: ignore[typeddict-item]
    if data.get("language") is not None:
        import capo_codebuild.types.language_type

        out["language"] = capo_codebuild.types.language_type._deserialize_aws_json_1_1(
            data["language"]
        )
    if data.get("images") is not None:
        import capo_codebuild.types.environment_images

        out["images"] = (
            capo_codebuild.types.environment_images._deserialize_aws_json_1_1(
                data["images"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> EnvironmentLanguage:
    out: EnvironmentLanguage = {}  # type: ignore[typeddict-item]
    if data.get("language") is not None:
        import capo_codebuild.types.language_type

        out["language"] = capo_codebuild.types.language_type._deserialize_cbor(
            data["language"]
        )
    if data.get("images") is not None:
        import capo_codebuild.types.environment_images

        out["images"] = capo_codebuild.types.environment_images._deserialize_cbor(
            data["images"]
        )
    return out
