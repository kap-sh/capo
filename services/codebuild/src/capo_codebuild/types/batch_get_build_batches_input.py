"""Generated from Smithy shape ``com.amazonaws.codebuild#BatchGetBuildBatchesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codebuild.types.build_batch_ids


class BatchGetBuildBatchesInput(TypedDict, closed=True):
    ids: "capo_codebuild.types.build_batch_ids.BuildBatchIds"
    """<p>An array that contains the batch build identifiers to retrieve.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchGetBuildBatchesInput) -> dict:
    out: dict = {}
    import capo_codebuild.types.build_batch_ids

    out["ids"] = capo_codebuild.types.build_batch_ids._serialize_aws_json_1_1(
        value["ids"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: BatchGetBuildBatchesInput) -> dict:
    out: dict = {}
    import capo_codebuild.types.build_batch_ids

    out["ids"] = capo_codebuild.types.build_batch_ids._serialize_cbor(value["ids"])
    return out
