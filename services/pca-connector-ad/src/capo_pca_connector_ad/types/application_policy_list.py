"""Generated from Smithy shape ``com.amazonaws.pcaconnectorad#ApplicationPolicyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pca_connector_ad.types.application_policy

ApplicationPolicyList: TypeAlias = list[
    "capo_pca_connector_ad.types.application_policy.ApplicationPolicy"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ApplicationPolicyList) -> list:
    import capo_pca_connector_ad.types.application_policy

    out: list = []
    for item in value:
        out.append(capo_pca_connector_ad.types.application_policy._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ApplicationPolicyList:
    import capo_pca_connector_ad.types.application_policy

    out: ApplicationPolicyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_pca_connector_ad.types.application_policy._deserialize_json(item)
        )
    return out
