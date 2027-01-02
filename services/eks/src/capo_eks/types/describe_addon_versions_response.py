"""Generated from Smithy shape ``com.amazonaws.eks#DescribeAddonVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.addons
    import capo_eks.types.string


class DescribeAddonVersionsResponse(TypedDict, closed=True):
    addons: NotRequired["capo_eks.types.addons.Addons"]
    """<p>The list of available versions with Kubernetes version compatibility and other properties.</p>"""
    next_token: NotRequired["capo_eks.types.string.String"]
    """<p>The <code>nextToken</code> value to include in a future <code>DescribeAddonVersions</code> request. When the results of a <code>DescribeAddonVersions</code> request exceed <code>maxResults</code>, you can use this value to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p> <note> <p>This token should be treated as an opaque identifier that is used only to retrieve the next items in a list and not for other programmatic purposes.</p> </note>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeAddonVersionsResponse:
    out: DescribeAddonVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("addons") is not None:
        import capo_eks.types.addons

        out["addons"] = capo_eks.types.addons._deserialize_json(data["addons"])
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
