"""Generated from Smithy shape ``com.amazonaws.codebuild#BuildBatchFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codebuild.types.status_type


class BuildBatchFilter(TypedDict, closed=True):
    status: NotRequired["capo_codebuild.types.status_type.StatusType"]
    """<p>The status of the batch builds to retrieve. Only batch builds that have this status will be retrieved.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BuildBatchFilter) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_codebuild.types.status_type

        out["status"] = capo_codebuild.types.status_type._serialize_aws_json_1_1(
            value["status"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: BuildBatchFilter) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_codebuild.types.status_type

        out["status"] = capo_codebuild.types.status_type._serialize_cbor(
            value["status"]
        )
    return out
