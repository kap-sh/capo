"""Generated from Smithy shape ``com.amazonaws.codebuild#BatchGetProjectsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codebuild.types.project_names


class BatchGetProjectsInput(TypedDict, closed=True):
    names: "capo_codebuild.types.project_names.ProjectNames"
    """<p>The names or ARNs of the build projects. To get information about a project shared with your Amazon Web Services account, its ARN must be specified. You cannot specify a shared project using its name.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchGetProjectsInput) -> dict:
    out: dict = {}
    import capo_codebuild.types.project_names

    out["names"] = capo_codebuild.types.project_names._serialize_aws_json_1_1(
        value["names"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: BatchGetProjectsInput) -> dict:
    out: dict = {}
    import capo_codebuild.types.project_names

    out["names"] = capo_codebuild.types.project_names._serialize_cbor(value["names"])
    return out
