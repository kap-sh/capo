"""Generated from Smithy shape ``com.amazonaws.codebuild#StartBuildBatchOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codebuild.types.build_batch


class StartBuildBatchOutput(TypedDict, closed=True):
    build_batch: NotRequired["capo_codebuild.types.build_batch.BuildBatch"]
    """<p>A <code>BuildBatch</code> object that contains information about the batch build.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StartBuildBatchOutput:
    out: StartBuildBatchOutput = {}  # type: ignore[typeddict-item]
    if data.get("buildBatch") is not None:
        import capo_codebuild.types.build_batch

        out["build_batch"] = capo_codebuild.types.build_batch._deserialize_aws_json_1_1(
            data["buildBatch"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> StartBuildBatchOutput:
    out: StartBuildBatchOutput = {}  # type: ignore[typeddict-item]
    if data.get("buildBatch") is not None:
        import capo_codebuild.types.build_batch

        out["build_batch"] = capo_codebuild.types.build_batch._deserialize_cbor(
            data["buildBatch"]
        )
    return out
