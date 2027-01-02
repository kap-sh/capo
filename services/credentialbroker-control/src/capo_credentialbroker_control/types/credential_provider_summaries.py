"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#CredentialProviderSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.credential_provider_summary

CredentialProviderSummaries: TypeAlias = list[
    "capo_credentialbroker_control.types.credential_provider_summary.CredentialProviderSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CredentialProviderSummaries:
    import capo_credentialbroker_control.types.credential_provider_summary

    out: CredentialProviderSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_credentialbroker_control.types.credential_provider_summary._deserialize_json(
                item
            )
        )
    return out
