"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#RevenueShareAllocation``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_revenue_measurement.types.allocation_effective_date_string
    import capo_partnercentral_revenue_measurement.types.allocation_status
    import capo_partnercentral_revenue_measurement.types.customer_aws_account_id
    import capo_partnercentral_revenue_measurement.types.entity_identifier
    import capo_partnercentral_revenue_measurement.types.entity_type
    import capo_partnercentral_revenue_measurement.types.revenue_attribution_allocation_action
    import capo_partnercentral_revenue_measurement.types.revenue_attribution_allocation_id
    import capo_partnercentral_revenue_measurement.types.revenue_share_percent


class RevenueShareAllocation(TypedDict, closed=True):
    action: "capo_partnercentral_revenue_measurement.types.revenue_attribution_allocation_action.RevenueAttributionAllocationAction"
    """<p>The operation type: CREATE or UPDATE.</p>"""
    revenue_attribution_allocation_id: NotRequired[
        "capo_partnercentral_revenue_measurement.types.revenue_attribution_allocation_id.RevenueAttributionAllocationId"
    ]
    """<p>The allocation to update. Required when Action is UPDATE.</p>"""
    entity_type: "capo_partnercentral_revenue_measurement.types.entity_type.EntityType"
    """<p>The type of the associated deal entity.</p>"""
    entity_identifier: "capo_partnercentral_revenue_measurement.types.entity_identifier.EntityIdentifier"
    """<p>The unique identifier of the associated deal entity.</p>"""
    customer_aws_account_id: "capo_partnercentral_revenue_measurement.types.customer_aws_account_id.CustomerAwsAccountId"
    """<p>The customer AWS account ID for this associated deal entity.</p>"""
    revenue_share_percent: "capo_partnercentral_revenue_measurement.types.revenue_share_percent.RevenueSharePercent"
    """<p>Revenue share percentage.</p>"""
    effective_from: "capo_partnercentral_revenue_measurement.types.allocation_effective_date_string.AllocationEffectiveDateString"
    """<p>The effective start date for this allocation.</p>"""
    effective_until: "capo_partnercentral_revenue_measurement.types.allocation_effective_date_string.AllocationEffectiveDateString"
    """<p>The effective end date for this allocation.</p>"""
    status: NotRequired[
        "capo_partnercentral_revenue_measurement.types.allocation_status.AllocationStatus"
    ]
    """<p>Allocation status. Defaults to ACTIVE on CREATE.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RevenueShareAllocation) -> dict:
    out: dict = {}
    import capo_partnercentral_revenue_measurement.types.revenue_attribution_allocation_action

    out["Action"] = (
        capo_partnercentral_revenue_measurement.types.revenue_attribution_allocation_action._serialize_cbor(
            value["action"]
        )
    )
    if "revenue_attribution_allocation_id" in value:
        out["RevenueAttributionAllocationId"] = value[
            "revenue_attribution_allocation_id"
        ]
    import capo_partnercentral_revenue_measurement.types.entity_type

    out["EntityType"] = (
        capo_partnercentral_revenue_measurement.types.entity_type._serialize_cbor(
            value["entity_type"]
        )
    )
    out["EntityIdentifier"] = value["entity_identifier"]
    out["CustomerAwsAccountId"] = value["customer_aws_account_id"]
    out["RevenueSharePercent"] = value["revenue_share_percent"]
    out["EffectiveFrom"] = value["effective_from"]
    out["EffectiveUntil"] = value["effective_until"]
    if "status" in value:
        import capo_partnercentral_revenue_measurement.types.allocation_status

        out["Status"] = (
            capo_partnercentral_revenue_measurement.types.allocation_status._serialize_cbor(
                value["status"]
            )
        )
    return out


def _redact_sensitive(value: RevenueShareAllocation) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "customer_aws_account_id" in value:
        out["customer_aws_account_id"] = "*** Sensitive Data Redacted ***"
    return out
