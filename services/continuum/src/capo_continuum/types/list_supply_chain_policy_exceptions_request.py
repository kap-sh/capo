"""Generated from Smithy shape ``com.amazonaws.continuum#ListSupplyChainPolicyExceptionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.next_token


class ListSupplyChainPolicyExceptionsRequest(TypedDict, closed=True):
    max_results: NotRequired["int"]
    """<p>The maximum number of policy exceptions to return, from 1 to 100.</p>"""
    next_token: NotRequired["capo_continuum.types.next_token.NextToken"]
    """<p>The token returned by a previous call, to get the next page of policy exceptions.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListSupplyChainPolicyExceptionsRequest) -> dict:
    out: dict = {}
    return out
