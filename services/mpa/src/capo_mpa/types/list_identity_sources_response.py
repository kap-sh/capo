"""Generated from Smithy shape ``com.amazonaws.mpa#ListIdentitySourcesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mpa.types.identity_sources
    import capo_mpa.types.token


class ListIdentitySourcesResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_mpa.types.token.Token"]
    """<p>If present, indicates that more output is available than is included in the current response. Use this value in the <code>NextToken</code> request parameter in a next call to the operation to get more output. You can repeat this until the <code>NextToken</code> response element returns <code>null</code>.</p>"""
    identity_sources: NotRequired["capo_mpa.types.identity_sources.IdentitySources"]
    """<p>A <code>IdentitySources</code>. Contains details for identity sources.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListIdentitySourcesResponse:
    out: ListIdentitySourcesResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("IdentitySources") is not None:
        import capo_mpa.types.identity_sources

        out["identity_sources"] = capo_mpa.types.identity_sources._deserialize_json(
            data["IdentitySources"]
        )
    return out
