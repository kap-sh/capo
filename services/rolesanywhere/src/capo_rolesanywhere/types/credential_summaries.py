"""Generated from Smithy shape ``com.amazonaws.rolesanywhere#CredentialSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rolesanywhere.types.credential_summary

CredentialSummaries: TypeAlias = list[
    "capo_rolesanywhere.types.credential_summary.CredentialSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CredentialSummaries:
    import capo_rolesanywhere.types.credential_summary

    out: CredentialSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rolesanywhere.types.credential_summary._deserialize_json(item))
    return out
