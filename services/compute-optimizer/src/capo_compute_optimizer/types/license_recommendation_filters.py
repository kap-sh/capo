"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#LicenseRecommendationFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.license_recommendation_filter

LicenseRecommendationFilters: TypeAlias = list[
    "capo_compute_optimizer.types.license_recommendation_filter.LicenseRecommendationFilter"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: LicenseRecommendationFilters) -> list:
    import capo_compute_optimizer.types.license_recommendation_filter

    out: list = []
    for item in value:
        out.append(
            capo_compute_optimizer.types.license_recommendation_filter._serialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: LicenseRecommendationFilters) -> list:
    import capo_compute_optimizer.types.license_recommendation_filter

    out: list = []
    for item in value:
        out.append(
            capo_compute_optimizer.types.license_recommendation_filter._serialize_cbor(
                item
            )
        )
    return out
