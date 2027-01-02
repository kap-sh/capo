"""Generated from Smithy shape ``com.amazonaws.iot#ProvisioningTemplateVersionListing``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.provisioning_template_version_summary

ProvisioningTemplateVersionListing: TypeAlias = list[
    "capo_iot.types.provisioning_template_version_summary.ProvisioningTemplateVersionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProvisioningTemplateVersionListing:
    import capo_iot.types.provisioning_template_version_summary

    out: ProvisioningTemplateVersionListing = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot.types.provisioning_template_version_summary._deserialize_json(item)
        )
    return out
