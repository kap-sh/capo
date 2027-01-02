"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#ProvisioningProfileListDefinition``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.provisioning_profile_summary

ProvisioningProfileListDefinition: TypeAlias = list[
    "capo_iot_managed_integrations.types.provisioning_profile_summary.ProvisioningProfileSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProvisioningProfileListDefinition:
    import capo_iot_managed_integrations.types.provisioning_profile_summary

    out: ProvisioningProfileListDefinition = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot_managed_integrations.types.provisioning_profile_summary._deserialize_json(
                item
            )
        )
    return out
