"""Generated from Smithy shape ``com.amazonaws.workspacesweb#IdentityProviderList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces_web.types.identity_provider_summary

IdentityProviderList: TypeAlias = list[
    "capo_workspaces_web.types.identity_provider_summary.IdentityProviderSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IdentityProviderList:
    import capo_workspaces_web.types.identity_provider_summary

    out: IdentityProviderList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces_web.types.identity_provider_summary._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: IdentityProviderList) -> list[Any]:
    import capo_workspaces_web.types.identity_provider_summary

    return [
        capo_workspaces_web.types.identity_provider_summary._redact_sensitive(item)
        for item in value
    ]
