"""Generated from Smithy shape ``com.amazonaws.servicequotas#ExcludedQuotaList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_quotas.types.excluded_limit

ExcludedQuotaList: TypeAlias = list[
    "capo_service_quotas.types.excluded_limit.ExcludedLimit"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ExcludedQuotaList) -> list:
    return list(value)
