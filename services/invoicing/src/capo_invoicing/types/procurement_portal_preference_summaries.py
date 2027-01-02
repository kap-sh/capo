"""Generated from Smithy shape ``com.amazonaws.invoicing#ProcurementPortalPreferenceSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_invoicing.types.procurement_portal_preference_summary

ProcurementPortalPreferenceSummaries: TypeAlias = list[
    "capo_invoicing.types.procurement_portal_preference_summary.ProcurementPortalPreferenceSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ProcurementPortalPreferenceSummaries:
    import capo_invoicing.types.procurement_portal_preference_summary

    out: ProcurementPortalPreferenceSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_invoicing.types.procurement_portal_preference_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
