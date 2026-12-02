"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#ListCredentialProviderPoolsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.credential_provider_pool_summaries
    import capo_credentialbroker_control.types.pagination_token


class ListCredentialProviderPoolsResponse(TypedDict, closed=True):
    items: "capo_credentialbroker_control.types.credential_provider_pool_summaries.CredentialProviderPoolSummaries"
    """<p>A page of credential provider pools, each a summary that omits the pool's encryption and IAM Identity Center configuration. Empty when the account has no pools, or none that match the requested filter.</p>"""
    next_token: NotRequired[
        "capo_credentialbroker_control.types.pagination_token.PaginationToken"
    ]
    """<p>Present when more results are available than this response contains; absent on the last page. Call <code>ListCredentialProviderPools</code> again with this value to get the next page, and repeat until a response comes back without a <code>nextToken</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListCredentialProviderPoolsResponse) -> dict:
    out: dict = {}
    import capo_credentialbroker_control.types.credential_provider_pool_summaries

    out["items"] = (
        capo_credentialbroker_control.types.credential_provider_pool_summaries.serialize_json(
            value["items"]
        )
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListCredentialProviderPoolsResponse:
    out: ListCredentialProviderPoolsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_credentialbroker_control.types.credential_provider_pool_summaries

        out["items"] = (
            capo_credentialbroker_control.types.credential_provider_pool_summaries.deserialize_json(
                data["items"]
            )
        )
    else:
        out["items"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
