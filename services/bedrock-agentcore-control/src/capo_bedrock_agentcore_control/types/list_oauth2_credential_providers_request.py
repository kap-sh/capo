"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#ListOauth2CredentialProvidersRequest``."""

from typing_extensions import NotRequired, TypedDict


class ListOauth2CredentialProvidersRequest(TypedDict, closed=True):
    next_token: NotRequired["str"]
    """<p>Pagination token.</p>"""
    max_results: NotRequired["int"]
    """<p>Maximum number of results to return.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListOauth2CredentialProvidersRequest) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out
