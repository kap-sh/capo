"""Generated from Smithy shape ``com.amazonaws.codebuild#StopBuildOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codebuild.types.build


class StopBuildOutput(TypedDict, closed=True):
    build: NotRequired["capo_codebuild.types.build.Build"]
    """<p>Information about the build.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StopBuildOutput:
    out: StopBuildOutput = {}  # type: ignore[typeddict-item]
    if data.get("build") is not None:
        import capo_codebuild.types.build

        out["build"] = capo_codebuild.types.build._deserialize_aws_json_1_1(
            data["build"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> StopBuildOutput:
    out: StopBuildOutput = {}  # type: ignore[typeddict-item]
    if data.get("build") is not None:
        import capo_codebuild.types.build

        out["build"] = capo_codebuild.types.build._deserialize_cbor(data["build"])
    return out
