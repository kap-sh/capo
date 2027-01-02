"""Generated from Smithy shape ``com.amazonaws.appsync#ListDomainNamesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.domain_name_configs
    import capo_appsync.types.pagination_token


class ListDomainNamesResponse(TypedDict, closed=True):
    domain_name_configs: NotRequired[
        "capo_appsync.types.domain_name_configs.DomainNameConfigs"
    ]
    """<p>Lists configurations for multiple domain names.</p>"""
    next_token: NotRequired["capo_appsync.types.pagination_token.PaginationToken"]
    """<p>An identifier that was returned from the previous call to this operation, which you can use to return the next set of items in the list.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDomainNamesResponse:
    out: ListDomainNamesResponse = {}  # type: ignore[typeddict-item]
    if data.get("domainNameConfigs") is not None:
        import capo_appsync.types.domain_name_configs

        out["domain_name_configs"] = (
            capo_appsync.types.domain_name_configs._deserialize_json(
                data["domainNameConfigs"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
