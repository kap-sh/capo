"""Generated from Smithy shape ``com.amazonaws.codebuild#BatchGetBuildBatchesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codebuild.types.build_batch_ids
    import capo_codebuild.types.build_batches


class BatchGetBuildBatchesOutput(TypedDict, closed=True):
    build_batches: NotRequired["capo_codebuild.types.build_batches.BuildBatches"]
    """<p>An array of <code>BuildBatch</code> objects that represent the retrieved batch builds.</p>"""
    build_batches_not_found: NotRequired[
        "capo_codebuild.types.build_batch_ids.BuildBatchIds"
    ]
    """<p>An array that contains the identifiers of any batch builds that are not found.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchGetBuildBatchesOutput:
    out: BatchGetBuildBatchesOutput = {}  # type: ignore[typeddict-item]
    if data.get("buildBatches") is not None:
        import capo_codebuild.types.build_batches

        out["build_batches"] = (
            capo_codebuild.types.build_batches._deserialize_aws_json_1_1(
                data["buildBatches"]
            )
        )
    if data.get("buildBatchesNotFound") is not None:
        import capo_codebuild.types.build_batch_ids

        out["build_batches_not_found"] = (
            capo_codebuild.types.build_batch_ids._deserialize_aws_json_1_1(
                data["buildBatchesNotFound"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> BatchGetBuildBatchesOutput:
    out: BatchGetBuildBatchesOutput = {}  # type: ignore[typeddict-item]
    if data.get("buildBatches") is not None:
        import capo_codebuild.types.build_batches

        out["build_batches"] = capo_codebuild.types.build_batches._deserialize_cbor(
            data["buildBatches"]
        )
    if data.get("buildBatchesNotFound") is not None:
        import capo_codebuild.types.build_batch_ids

        out["build_batches_not_found"] = (
            capo_codebuild.types.build_batch_ids._deserialize_cbor(
                data["buildBatchesNotFound"]
            )
        )
    return out
