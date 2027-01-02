"""Generated from Smithy shape ``com.amazonaws.codebuild#ListBuildsForProjectOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codebuild.types.build_ids
    import capo_codebuild.types.string


class ListBuildsForProjectOutput(TypedDict, closed=True):
    ids: NotRequired["capo_codebuild.types.build_ids.BuildIds"]
    """<p>A list of build identifiers for the specified build project, with each build ID representing a single build.</p>"""
    next_token: NotRequired["capo_codebuild.types.string.String"]
    """<p>If there are more than 100 items in the list, only the first 100 items are returned, along with a unique string called a <i>nextToken</i>. To get the next batch of items in the list, call this operation again, adding the next token to the call.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListBuildsForProjectOutput:
    out: ListBuildsForProjectOutput = {}  # type: ignore[typeddict-item]
    if data.get("ids") is not None:
        import capo_codebuild.types.build_ids

        out["ids"] = capo_codebuild.types.build_ids._deserialize_aws_json_1_1(
            data["ids"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListBuildsForProjectOutput:
    out: ListBuildsForProjectOutput = {}  # type: ignore[typeddict-item]
    if data.get("ids") is not None:
        import capo_codebuild.types.build_ids

        out["ids"] = capo_codebuild.types.build_ids._deserialize_cbor(data["ids"])
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
