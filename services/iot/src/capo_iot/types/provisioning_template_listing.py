"""Generated from Smithy shape ``com.amazonaws.iot#ProvisioningTemplateListing``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.provisioning_template_summary

ProvisioningTemplateListing: TypeAlias = list[
    "capo_iot.types.provisioning_template_summary.ProvisioningTemplateSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProvisioningTemplateListing:
    import capo_iot.types.provisioning_template_summary

    out: ProvisioningTemplateListing = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.provisioning_template_summary._deserialize_json(item))
    return out
