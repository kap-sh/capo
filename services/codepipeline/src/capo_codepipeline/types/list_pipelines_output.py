"""Generated from Smithy shape ``com.amazonaws.codepipeline#ListPipelinesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codepipeline.types.next_token
    import capo_codepipeline.types.pipeline_list


class ListPipelinesOutput(TypedDict, closed=True):
    pipelines: NotRequired["capo_codepipeline.types.pipeline_list.PipelineList"]
    """<p>The list of pipelines.</p>"""
    next_token: NotRequired["capo_codepipeline.types.next_token.NextToken"]
    """<p>If the amount of returned information is significantly large, an identifier is also returned. It can be used in a subsequent list pipelines call to return the next set of pipelines in the list.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListPipelinesOutput:
    out: ListPipelinesOutput = {}  # type: ignore[typeddict-item]
    if data.get("pipelines") is not None:
        import capo_codepipeline.types.pipeline_list

        out["pipelines"] = (
            capo_codepipeline.types.pipeline_list._deserialize_aws_json_1_1(
                data["pipelines"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListPipelinesOutput:
    out: ListPipelinesOutput = {}  # type: ignore[typeddict-item]
    if data.get("pipelines") is not None:
        import capo_codepipeline.types.pipeline_list

        out["pipelines"] = capo_codepipeline.types.pipeline_list._deserialize_cbor(
            data["pipelines"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
