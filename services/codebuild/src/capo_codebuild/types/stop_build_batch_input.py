"""Generated from Smithy shape ``com.amazonaws.codebuild#StopBuildBatchInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codebuild.types.non_empty_string


class StopBuildBatchInput(TypedDict, closed=True):
    id: "capo_codebuild.types.non_empty_string.NonEmptyString"
    """<p>The identifier of the batch build to stop.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StopBuildBatchInput) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StopBuildBatchInput) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    return out
