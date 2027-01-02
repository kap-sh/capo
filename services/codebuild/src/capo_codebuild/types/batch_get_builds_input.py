"""Generated from Smithy shape ``com.amazonaws.codebuild#BatchGetBuildsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codebuild.types.build_ids


class BatchGetBuildsInput(TypedDict, closed=True):
    ids: "capo_codebuild.types.build_ids.BuildIds"
    """<p>The IDs of the builds.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchGetBuildsInput) -> dict:
    out: dict = {}
    import capo_codebuild.types.build_ids

    out["ids"] = capo_codebuild.types.build_ids._serialize_aws_json_1_1(value["ids"])
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: BatchGetBuildsInput) -> dict:
    out: dict = {}
    import capo_codebuild.types.build_ids

    out["ids"] = capo_codebuild.types.build_ids._serialize_cbor(value["ids"])
    return out
