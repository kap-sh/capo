"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#UpdateMarketplaceRevenueShareAllocationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_partnercentral_revenue_measurement.types.allocation_effective_date_string
    import capo_partnercentral_revenue_measurement.types.allocation_status
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_allocation_id
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_id
    import capo_partnercentral_revenue_measurement.types.revenue_share_percent
    import capo_partnercentral_revenue_measurement.types.revision_token


class UpdateMarketplaceRevenueShareAllocationOutput(TypedDict, closed=True):
    marketplace_revenue_share_allocation_id: "capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_allocation_id.MarketplaceRevenueShareAllocationId"
    """<p>The unique identifier of the updated allocation.</p>"""
    marketplace_revenue_share_identifier: NotRequired[
        "capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_id.MarketplaceRevenueShareId"
    ]
    """<p>The parent marketplace revenue share, short ID form (mrs-...).</p>"""
    effective_from: "capo_partnercentral_revenue_measurement.types.allocation_effective_date_string.AllocationEffectiveDateString"
    """<p>The effective start date of the allocation.</p>"""
    effective_until: NotRequired[
        "capo_partnercentral_revenue_measurement.types.allocation_effective_date_string.AllocationEffectiveDateString"
    ]
    """<p>The effective end date of the allocation.</p>"""
    revenue_share_percent: "capo_partnercentral_revenue_measurement.types.revenue_share_percent.RevenueSharePercent"
    """<p>The revenue share percentage.</p>"""
    status: "capo_partnercentral_revenue_measurement.types.allocation_status.AllocationStatus"
    """<p>The status of the allocation.</p>"""
    created_date: NotRequired["datetime.datetime"]
    """<p>The date when the allocation was created.</p>"""
    last_modified_date: NotRequired["datetime.datetime"]
    """<p>The date when the allocation was last modified.</p>"""
    marketplace_revenue_share_revision: NotRequired[
        "capo_partnercentral_revenue_measurement.types.revision_token.RevisionToken"
    ]
    """<p>The revision of the parent marketplace revenue share at which the update was committed.</p>"""
    marketplace_revenue_share_latest_revision: NotRequired[
        "capo_partnercentral_revenue_measurement.types.revision_token.RevisionToken"
    ]
    """<p>The latest revision of the parent marketplace revenue share after the update.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: UpdateMarketplaceRevenueShareAllocationOutput) -> dict:
    out: dict = {}
    out["MarketplaceRevenueShareAllocationId"] = value[
        "marketplace_revenue_share_allocation_id"
    ]
    if "marketplace_revenue_share_identifier" in value:
        out["MarketplaceRevenueShareIdentifier"] = value[
            "marketplace_revenue_share_identifier"
        ]
    out["EffectiveFrom"] = value["effective_from"]
    if "effective_until" in value:
        out["EffectiveUntil"] = value["effective_until"]
    out["RevenueSharePercent"] = value["revenue_share_percent"]
    import capo_partnercentral_revenue_measurement.types.allocation_status

    out["Status"] = (
        capo_partnercentral_revenue_measurement.types.allocation_status.serialize_cbor(
            value["status"]
        )
    )
    if "created_date" in value:
        import capo_partnercentral_revenue_measurement.types._prelude.timestamp

        out["CreatedDate"] = (
            capo_partnercentral_revenue_measurement.types._prelude.timestamp.serialize_cbor(
                value["created_date"]
            )
        )
    if "last_modified_date" in value:
        import capo_partnercentral_revenue_measurement.types._prelude.timestamp

        out["LastModifiedDate"] = (
            capo_partnercentral_revenue_measurement.types._prelude.timestamp.serialize_cbor(
                value["last_modified_date"]
            )
        )
    if "marketplace_revenue_share_revision" in value:
        out["MarketplaceRevenueShareRevision"] = value[
            "marketplace_revenue_share_revision"
        ]
    if "marketplace_revenue_share_latest_revision" in value:
        out["MarketplaceRevenueShareLatestRevision"] = value[
            "marketplace_revenue_share_latest_revision"
        ]
    return out


def deserialize_cbor(data: dict) -> UpdateMarketplaceRevenueShareAllocationOutput:
    out: UpdateMarketplaceRevenueShareAllocationOutput = {}  # type: ignore[typeddict-item]
    if data.get("MarketplaceRevenueShareAllocationId") is not None:
        out["marketplace_revenue_share_allocation_id"] = data[
            "MarketplaceRevenueShareAllocationId"
        ]
    else:
        out["marketplace_revenue_share_allocation_id"] = ""
    if data.get("MarketplaceRevenueShareIdentifier") is not None:
        out["marketplace_revenue_share_identifier"] = data[
            "MarketplaceRevenueShareIdentifier"
        ]
    if data.get("EffectiveFrom") is not None:
        out["effective_from"] = data["EffectiveFrom"]
    else:
        out["effective_from"] = ""
    if data.get("EffectiveUntil") is not None:
        out["effective_until"] = data["EffectiveUntil"]
    if data.get("RevenueSharePercent") is not None:
        out["revenue_share_percent"] = data["RevenueSharePercent"]
    else:
        out["revenue_share_percent"] = ""
    if data.get("Status") is not None:
        import capo_partnercentral_revenue_measurement.types.allocation_status

        out["status"] = (
            capo_partnercentral_revenue_measurement.types.allocation_status.deserialize_cbor(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_partnercentral_revenue_measurement.types.allocation_status.AllocationStatus",
            "",
        )
    if data.get("CreatedDate") is not None:
        import capo_partnercentral_revenue_measurement.types._prelude.timestamp

        out["created_date"] = (
            capo_partnercentral_revenue_measurement.types._prelude.timestamp.deserialize_cbor(
                data["CreatedDate"]
            )
        )
    if data.get("LastModifiedDate") is not None:
        import capo_partnercentral_revenue_measurement.types._prelude.timestamp

        out["last_modified_date"] = (
            capo_partnercentral_revenue_measurement.types._prelude.timestamp.deserialize_cbor(
                data["LastModifiedDate"]
            )
        )
    if data.get("MarketplaceRevenueShareRevision") is not None:
        out["marketplace_revenue_share_revision"] = data[
            "MarketplaceRevenueShareRevision"
        ]
    if data.get("MarketplaceRevenueShareLatestRevision") is not None:
        out["marketplace_revenue_share_latest_revision"] = data[
            "MarketplaceRevenueShareLatestRevision"
        ]
    return out
