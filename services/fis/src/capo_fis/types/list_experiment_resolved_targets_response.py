"""Generated from Smithy shape ``com.amazonaws.fis#ListExperimentResolvedTargetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.next_token
    import capo_fis.types.resolved_target_list


class ListExperimentResolvedTargetsResponse(TypedDict, closed=True):
    resolved_targets: NotRequired[
        "capo_fis.types.resolved_target_list.ResolvedTargetList"
    ]
    """<p>The resolved targets.</p>"""
    next_token: NotRequired["capo_fis.types.next_token.NextToken"]
    """<p>The token to use to retrieve the next page of results. This value is null when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListExperimentResolvedTargetsResponse:
    out: ListExperimentResolvedTargetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("resolvedTargets") is not None:
        import capo_fis.types.resolved_target_list

        out["resolved_targets"] = capo_fis.types.resolved_target_list._deserialize_json(
            data["resolvedTargets"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
