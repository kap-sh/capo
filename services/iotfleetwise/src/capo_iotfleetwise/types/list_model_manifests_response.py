"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#ListModelManifestsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotfleetwise.types.model_manifest_summaries
    import capo_iotfleetwise.types.next_token


class ListModelManifestsResponse(TypedDict, closed=True):
    summaries: NotRequired[
        "capo_iotfleetwise.types.model_manifest_summaries.modelManifestSummaries"
    ]
    """<p> A list of information about vehicle models.</p>"""
    next_token: NotRequired["capo_iotfleetwise.types.next_token.nextToken"]
    """<p> The token to retrieve the next set of results, or <code>null</code> if there are no more results. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListModelManifestsResponse:
    out: ListModelManifestsResponse = {}  # type: ignore[typeddict-item]
    if data.get("summaries") is not None:
        import capo_iotfleetwise.types.model_manifest_summaries

        out["summaries"] = (
            capo_iotfleetwise.types.model_manifest_summaries._deserialize_aws_json_1_0(
                data["summaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
