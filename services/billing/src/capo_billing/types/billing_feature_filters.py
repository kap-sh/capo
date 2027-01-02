"""Generated from Smithy shape ``com.amazonaws.billing#BillingFeatureFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_billing.types.billing_feature_filter

BillingFeatureFilters: TypeAlias = list[
    "capo_billing.types.billing_feature_filter.BillingFeatureFilter"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: BillingFeatureFilters) -> list:
    import capo_billing.types.billing_feature_filter

    out: list = []
    for item in value:
        out.append(
            capo_billing.types.billing_feature_filter._serialize_aws_json_1_0(item)
        )
    return out
