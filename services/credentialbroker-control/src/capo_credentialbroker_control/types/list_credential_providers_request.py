"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#ListCredentialProvidersRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.credential_provider_pool_identifier
    import capo_credentialbroker_control.types.name_filter
    import capo_credentialbroker_control.types.pagination_token
    import capo_credentialbroker_control.types.provider_type_filter


class ListCredentialProvidersRequest(TypedDict, closed=True):
    credential_provider_pool_identifier: "capo_credentialbroker_control.types.credential_provider_pool_identifier.CredentialProviderPoolIdentifier"
    """<p>Parent pool identifier. Accepts an ARN or service-generated ID.</p>"""
    name_contains: NotRequired[
        "capo_credentialbroker_control.types.name_filter.NameFilter"
    ]
    """<p>Return only providers whose name contains this substring. Matching is case-sensitive. Omit to return providers of any name.</p>"""
    provider_types: NotRequired[
        "capo_credentialbroker_control.types.provider_type_filter.ProviderTypeFilter"
    ]
    """<p>Provider types to include. When omitted, all provider types are returned.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of providers to return in one page. The service might return fewer than the number you request even when more results are available, so check <code>nextToken</code> on every response rather than inferring from the number of items returned.</p>"""
    next_token: NotRequired[
        "capo_credentialbroker_control.types.pagination_token.PaginationToken"
    ]
    """<p>Continues a previous <code>ListCredentialProviders</code> call. Set it to the <code>nextToken</code> the previous response returned, passed back unchanged. Valid only when you received a <code>nextToken</code>; there is no dedicated error for a token that is invalid or no longer current, so one is rejected as <code>ValidationException</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListCredentialProvidersRequest) -> dict:
    out: dict = {}
    out["credentialProviderPoolIdentifier"] = value[
        "credential_provider_pool_identifier"
    ]
    if "name_contains" in value:
        out["nameContains"] = value["name_contains"]
    if "provider_types" in value:
        import capo_credentialbroker_control.types.provider_type_filter

        out["providerTypes"] = (
            capo_credentialbroker_control.types.provider_type_filter.serialize_json(
                value["provider_types"]
            )
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListCredentialProvidersRequest:
    out: ListCredentialProvidersRequest = {}  # type: ignore[typeddict-item]
    if data.get("credentialProviderPoolIdentifier") is not None:
        out["credential_provider_pool_identifier"] = data[
            "credentialProviderPoolIdentifier"
        ]
    else:
        out["credential_provider_pool_identifier"] = ""
    if data.get("nameContains") is not None:
        out["name_contains"] = data["nameContains"]
    if data.get("providerTypes") is not None:
        import capo_credentialbroker_control.types.provider_type_filter

        out["provider_types"] = (
            capo_credentialbroker_control.types.provider_type_filter.deserialize_json(
                data["providerTypes"]
            )
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
