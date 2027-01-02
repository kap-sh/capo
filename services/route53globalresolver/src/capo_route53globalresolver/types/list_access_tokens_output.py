"""Generated from Smithy shape ``com.amazonaws.route53globalresolver#ListAccessTokensOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53globalresolver.types.access_tokens


class ListAccessTokensOutput(TypedDict, closed=True):
    next_token: NotRequired["str"]
    """<p>A pagination token used for large sets of results that can't be returned in a single response. Provide this token in the next call to get the results not returned in this call.</p>"""
    access_tokens: NotRequired[
        "capo_route53globalresolver.types.access_tokens.AccessTokens"
    ]
    """<p>List of the tokens.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAccessTokensOutput:
    out: ListAccessTokensOutput = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("accessTokens") is not None:
        import capo_route53globalresolver.types.access_tokens

        out["access_tokens"] = (
            capo_route53globalresolver.types.access_tokens._deserialize_json(
                data["accessTokens"]
            )
        )
    return out
