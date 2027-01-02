"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#RDSDBStorageRecommendationOption``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer.types.db_storage_configuration
    import capo_compute_optimizer.types.rank
    import capo_compute_optimizer.types.rds_estimated_monthly_volume_io_ps_cost_variation
    import capo_compute_optimizer.types.rds_storage_savings_opportunity_after_discounts
    import capo_compute_optimizer.types.savings_opportunity


class RDSDBStorageRecommendationOption(TypedDict, closed=True):
    storage_configuration: NotRequired[
        "capo_compute_optimizer.types.db_storage_configuration.DBStorageConfiguration"
    ]
    """<p> The recommended storage configuration. </p>"""
    rank: "capo_compute_optimizer.types.rank.Rank"
    """<p> The rank identifier of the DB storage recommendation option. </p>"""
    savings_opportunity: NotRequired[
        "capo_compute_optimizer.types.savings_opportunity.SavingsOpportunity"
    ]
    savings_opportunity_after_discounts: NotRequired[
        "capo_compute_optimizer.types.rds_storage_savings_opportunity_after_discounts.RDSStorageSavingsOpportunityAfterDiscounts"
    ]
    """<p> Describes the savings opportunity for DB storage recommendations or for the recommendation option. </p> <p> Savings opportunity represents the estimated monthly savings after applying Savings Plans discounts. You can achieve this by implementing a given Compute Optimizer recommendation. </p>"""
    estimated_monthly_volume_io_ps_cost_variation: NotRequired[
        "capo_compute_optimizer.types.rds_estimated_monthly_volume_io_ps_cost_variation.RDSEstimatedMonthlyVolumeIOPsCostVariation"
    ]
    """<p> The projected level of variation in monthly I/O costs for the DB storage recommendation option. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> RDSDBStorageRecommendationOption:
    out: RDSDBStorageRecommendationOption = {}  # type: ignore[typeddict-item]
    if data.get("storageConfiguration") is not None:
        import capo_compute_optimizer.types.db_storage_configuration

        out["storage_configuration"] = (
            capo_compute_optimizer.types.db_storage_configuration._deserialize_aws_json_1_0(
                data["storageConfiguration"]
            )
        )
    if data.get("rank") is not None:
        out["rank"] = data["rank"]
    else:
        out["rank"] = 0
    if data.get("savingsOpportunity") is not None:
        import capo_compute_optimizer.types.savings_opportunity

        out["savings_opportunity"] = (
            capo_compute_optimizer.types.savings_opportunity._deserialize_aws_json_1_0(
                data["savingsOpportunity"]
            )
        )
    if data.get("savingsOpportunityAfterDiscounts") is not None:
        import capo_compute_optimizer.types.rds_storage_savings_opportunity_after_discounts

        out["savings_opportunity_after_discounts"] = (
            capo_compute_optimizer.types.rds_storage_savings_opportunity_after_discounts._deserialize_aws_json_1_0(
                data["savingsOpportunityAfterDiscounts"]
            )
        )
    if data.get("estimatedMonthlyVolumeIOPsCostVariation") is not None:
        import capo_compute_optimizer.types.rds_estimated_monthly_volume_io_ps_cost_variation

        out["estimated_monthly_volume_io_ps_cost_variation"] = (
            capo_compute_optimizer.types.rds_estimated_monthly_volume_io_ps_cost_variation._deserialize_aws_json_1_0(
                data["estimatedMonthlyVolumeIOPsCostVariation"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> RDSDBStorageRecommendationOption:
    out: RDSDBStorageRecommendationOption = {}  # type: ignore[typeddict-item]
    if data.get("storageConfiguration") is not None:
        import capo_compute_optimizer.types.db_storage_configuration

        out["storage_configuration"] = (
            capo_compute_optimizer.types.db_storage_configuration._deserialize_cbor(
                data["storageConfiguration"]
            )
        )
    if data.get("rank") is not None:
        out["rank"] = data["rank"]
    else:
        out["rank"] = 0
    if data.get("savingsOpportunity") is not None:
        import capo_compute_optimizer.types.savings_opportunity

        out["savings_opportunity"] = (
            capo_compute_optimizer.types.savings_opportunity._deserialize_cbor(
                data["savingsOpportunity"]
            )
        )
    if data.get("savingsOpportunityAfterDiscounts") is not None:
        import capo_compute_optimizer.types.rds_storage_savings_opportunity_after_discounts

        out["savings_opportunity_after_discounts"] = (
            capo_compute_optimizer.types.rds_storage_savings_opportunity_after_discounts._deserialize_cbor(
                data["savingsOpportunityAfterDiscounts"]
            )
        )
    if data.get("estimatedMonthlyVolumeIOPsCostVariation") is not None:
        import capo_compute_optimizer.types.rds_estimated_monthly_volume_io_ps_cost_variation

        out["estimated_monthly_volume_io_ps_cost_variation"] = (
            capo_compute_optimizer.types.rds_estimated_monthly_volume_io_ps_cost_variation._deserialize_cbor(
                data["estimatedMonthlyVolumeIOPsCostVariation"]
            )
        )
    return out
