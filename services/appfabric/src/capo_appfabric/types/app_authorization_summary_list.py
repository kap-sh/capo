"""Generated from Smithy shape ``com.amazonaws.appfabric#AppAuthorizationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appfabric.types.app_authorization_summary

AppAuthorizationSummaryList: TypeAlias = list[
    "capo_appfabric.types.app_authorization_summary.AppAuthorizationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AppAuthorizationSummaryList:
    import capo_appfabric.types.app_authorization_summary

    out: AppAuthorizationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appfabric.types.app_authorization_summary._deserialize_json(item)
        )
    return out
