"""Generated from Smithy shape ``com.amazonaws.codebuild#BatchGetProjectsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codebuild.types.project_names
    import capo_codebuild.types.projects


class BatchGetProjectsOutput(TypedDict, closed=True):
    projects: NotRequired["capo_codebuild.types.projects.Projects"]
    """<p>Information about the requested build projects.</p>"""
    projects_not_found: NotRequired["capo_codebuild.types.project_names.ProjectNames"]
    """<p>The names of build projects for which information could not be found.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchGetProjectsOutput:
    out: BatchGetProjectsOutput = {}  # type: ignore[typeddict-item]
    if data.get("projects") is not None:
        import capo_codebuild.types.projects

        out["projects"] = capo_codebuild.types.projects._deserialize_aws_json_1_1(
            data["projects"]
        )
    if data.get("projectsNotFound") is not None:
        import capo_codebuild.types.project_names

        out["projects_not_found"] = (
            capo_codebuild.types.project_names._deserialize_aws_json_1_1(
                data["projectsNotFound"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> BatchGetProjectsOutput:
    out: BatchGetProjectsOutput = {}  # type: ignore[typeddict-item]
    if data.get("projects") is not None:
        import capo_codebuild.types.projects

        out["projects"] = capo_codebuild.types.projects._deserialize_cbor(
            data["projects"]
        )
    if data.get("projectsNotFound") is not None:
        import capo_codebuild.types.project_names

        out["projects_not_found"] = (
            capo_codebuild.types.project_names._deserialize_cbor(
                data["projectsNotFound"]
            )
        )
    return out
