"""Generated from Smithy shape ``com.amazonaws.quicksight#ExternalIdpConfidentialClientSecretList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.external_idp_confidential_client_secret

ExternalIdpConfidentialClientSecretList: TypeAlias = list[
    "capo_quicksight.types.external_idp_confidential_client_secret.ExternalIdpConfidentialClientSecret"
]


# --- restJson1 ser/de ---
def serialize_json(value: ExternalIdpConfidentialClientSecretList) -> list:
    import capo_quicksight.types.external_idp_confidential_client_secret

    out: list = []
    for item in value:
        out.append(
            capo_quicksight.types.external_idp_confidential_client_secret.serialize_json(
                item
            )
        )
    return out


def deserialize_json(data: list) -> ExternalIdpConfidentialClientSecretList:
    import capo_quicksight.types.external_idp_confidential_client_secret

    out: ExternalIdpConfidentialClientSecretList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.external_idp_confidential_client_secret.deserialize_json(
                item
            )
        )
    return out
