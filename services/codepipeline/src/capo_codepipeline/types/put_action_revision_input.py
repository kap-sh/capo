"""Generated from Smithy shape ``com.amazonaws.codepipeline#PutActionRevisionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codepipeline.types.action_name
    import capo_codepipeline.types.action_revision
    import capo_codepipeline.types.pipeline_name
    import capo_codepipeline.types.stage_name


class PutActionRevisionInput(TypedDict, closed=True):
    pipeline_name: "capo_codepipeline.types.pipeline_name.PipelineName"
    """<p>The name of the pipeline that starts processing the revision to the source.</p>"""
    stage_name: "capo_codepipeline.types.stage_name.StageName"
    """<p>The name of the stage that contains the action that acts on the revision.</p>"""
    action_name: "capo_codepipeline.types.action_name.ActionName"
    """<p>The name of the action that processes the revision.</p>"""
    action_revision: "capo_codepipeline.types.action_revision.ActionRevision"
    """<p>Represents information about the version (or revision) of an action.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PutActionRevisionInput) -> dict:
    out: dict = {}
    out["pipelineName"] = value["pipeline_name"]
    out["stageName"] = value["stage_name"]
    out["actionName"] = value["action_name"]
    import capo_codepipeline.types.action_revision

    out["actionRevision"] = (
        capo_codepipeline.types.action_revision._serialize_aws_json_1_1(
            value["action_revision"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PutActionRevisionInput) -> dict:
    out: dict = {}
    out["pipelineName"] = value["pipeline_name"]
    out["stageName"] = value["stage_name"]
    out["actionName"] = value["action_name"]
    import capo_codepipeline.types.action_revision

    out["actionRevision"] = capo_codepipeline.types.action_revision._serialize_cbor(
        value["action_revision"]
    )
    return out
