"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#ListModelVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lookoutequipment.types.model_version_summaries
    import capo_lookoutequipment.types.next_token


class ListModelVersionsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_lookoutequipment.types.next_token.NextToken"]
    """<p>If the total number of results exceeds the limit that the response can display, the response returns an opaque pagination token indicating where to continue the listing of machine learning model versions. Use this token in the <code>NextToken</code> field in the request to list the next page of results.</p>"""
    model_version_summaries: NotRequired[
        "capo_lookoutequipment.types.model_version_summaries.ModelVersionSummaries"
    ]
    """<p>Provides information on the specified model version, including the created time, model and dataset ARNs, and status.</p> <note> <p>If you don't supply the <code>ModelName</code> request parameter, or if you supply the name of a model that doesn't exist, <code>ListModelVersions</code> returns an empty array in <code>ModelVersionSummaries</code>. </p> </note>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListModelVersionsResponse:
    out: ListModelVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("ModelVersionSummaries") is not None:
        import capo_lookoutequipment.types.model_version_summaries

        out["model_version_summaries"] = (
            capo_lookoutequipment.types.model_version_summaries._deserialize_aws_json_1_0(
                data["ModelVersionSummaries"]
            )
        )
    return out
