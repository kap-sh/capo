"""Generated from Smithy shape ``com.amazonaws.codebuild#ListProjectsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codebuild.types.project_names
    import capo_codebuild.types.string


class ListProjectsOutput(TypedDict, closed=True):
    next_token: NotRequired["capo_codebuild.types.string.String"]
    """<p>If there are more than 100 items in the list, only the first 100 items are returned, along with a unique string called a <i>nextToken</i>. To get the next batch of items in the list, call this operation again, adding the next token to the call.</p>"""
    projects: NotRequired["capo_codebuild.types.project_names.ProjectNames"]
    """<p>The list of build project names, with each build project name representing a single build project.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListProjectsOutput:
    out: ListProjectsOutput = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("projects") is not None:
        import capo_codebuild.types.project_names

        out["projects"] = capo_codebuild.types.project_names._deserialize_aws_json_1_1(
            data["projects"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListProjectsOutput:
    out: ListProjectsOutput = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("projects") is not None:
        import capo_codebuild.types.project_names

        out["projects"] = capo_codebuild.types.project_names._deserialize_cbor(
            data["projects"]
        )
    return out
