"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#CredentialProviderPoolSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.credential_provider_pool_summary

CredentialProviderPoolSummaries: TypeAlias = list[
    "capo_credentialbroker_control.types.credential_provider_pool_summary.CredentialProviderPoolSummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: CredentialProviderPoolSummaries) -> list:
    import capo_credentialbroker_control.types.credential_provider_pool_summary

    out: list = []
    for item in value:
        out.append(
            capo_credentialbroker_control.types.credential_provider_pool_summary.serialize_json(
                item
            )
        )
    return out


def deserialize_json(data: list) -> CredentialProviderPoolSummaries:
    import capo_credentialbroker_control.types.credential_provider_pool_summary

    out: CredentialProviderPoolSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_credentialbroker_control.types.credential_provider_pool_summary.deserialize_json(
                item
            )
        )
    return out
