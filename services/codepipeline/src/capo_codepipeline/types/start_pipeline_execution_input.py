"""Generated from Smithy shape ``com.amazonaws.codepipeline#StartPipelineExecutionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codepipeline.types.client_request_token
    import capo_codepipeline.types.pipeline_name
    import capo_codepipeline.types.pipeline_variable_list
    import capo_codepipeline.types.source_revision_override_list


class StartPipelineExecutionInput(TypedDict, closed=True):
    name: "capo_codepipeline.types.pipeline_name.PipelineName"
    """<p>The name of the pipeline to start.</p>"""
    variables: NotRequired[
        "capo_codepipeline.types.pipeline_variable_list.PipelineVariableList"
    ]
    r"""<p>A list that overrides pipeline variables for a pipeline execution that's being started. Variable names must match <code>[A-Za-z0-9@\-_]+</code>, and the values can be anything except an empty string.</p>"""
    client_request_token: NotRequired[
        "capo_codepipeline.types.client_request_token.ClientRequestToken"
    ]
    """<p>The system-generated unique ID used to identify a unique execution request.</p>"""
    source_revisions: NotRequired[
        "capo_codepipeline.types.source_revision_override_list.SourceRevisionOverrideList"
    ]
    """<p>A list that allows you to specify, or override, the source revision for a pipeline execution that's being started. A source revision is the version with all the changes to your application code, or source artifact, for the pipeline execution.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StartPipelineExecutionInput) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "variables" in value:
        import capo_codepipeline.types.pipeline_variable_list

        out["variables"] = (
            capo_codepipeline.types.pipeline_variable_list._serialize_aws_json_1_1(
                value["variables"]
            )
        )
    if "client_request_token" in value:
        out["clientRequestToken"] = value["client_request_token"]
    if "source_revisions" in value:
        import capo_codepipeline.types.source_revision_override_list

        out["sourceRevisions"] = (
            capo_codepipeline.types.source_revision_override_list._serialize_aws_json_1_1(
                value["source_revisions"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StartPipelineExecutionInput) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "variables" in value:
        import capo_codepipeline.types.pipeline_variable_list

        out["variables"] = (
            capo_codepipeline.types.pipeline_variable_list._serialize_cbor(
                value["variables"]
            )
        )
    if "client_request_token" in value:
        out["clientRequestToken"] = value["client_request_token"]
    if "source_revisions" in value:
        import capo_codepipeline.types.source_revision_override_list

        out["sourceRevisions"] = (
            capo_codepipeline.types.source_revision_override_list._serialize_cbor(
                value["source_revisions"]
            )
        )
    return out
