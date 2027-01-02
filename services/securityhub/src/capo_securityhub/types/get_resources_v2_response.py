"""Generated from Smithy shape ``com.amazonaws.securityhub#GetResourcesV2Response``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.next_token
    import capo_securityhub.types.resources


class GetResourcesV2Response(TypedDict, closed=True):
    resources: NotRequired["capo_securityhub.types.resources.Resources"]
    """<p>An array of resources returned by the operation.</p>"""
    next_token: NotRequired["capo_securityhub.types.next_token.NextToken"]
    """<p>The pagination token to use to request the next page of results. Otherwise, this parameter is null.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetResourcesV2Response:
    out: GetResourcesV2Response = {}  # type: ignore[typeddict-item]
    if data.get("Resources") is not None:
        import capo_securityhub.types.resources

        out["resources"] = capo_securityhub.types.resources._deserialize_json(
            data["Resources"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
