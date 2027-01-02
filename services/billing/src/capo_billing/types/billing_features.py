"""Generated from Smithy shape ``com.amazonaws.billing#BillingFeatures``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_billing.types.billing_feature

BillingFeatures: TypeAlias = list["capo_billing.types.billing_feature.BillingFeature"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: BillingFeatures) -> list:
    import capo_billing.types.billing_feature

    out: list = []
    for item in value:
        out.append(capo_billing.types.billing_feature._serialize_aws_json_1_0(item))
    return out
