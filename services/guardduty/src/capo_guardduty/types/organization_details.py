"""Generated from Smithy shape ``com.amazonaws.guardduty#OrganizationDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.organization_statistics
    import capo_guardduty.types.timestamp


class OrganizationDetails(TypedDict, closed=True):
    updated_at: NotRequired["capo_guardduty.types.timestamp.Timestamp"]
    """<p>The timestamp at which the organization statistics was last updated. This is in UTC format.</p>"""
    organization_statistics: NotRequired[
        "capo_guardduty.types.organization_statistics.OrganizationStatistics"
    ]
    """<p>Information about the GuardDuty coverage statistics for members in your Amazon Web Services organization.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OrganizationDetails:
    out: OrganizationDetails = {}  # type: ignore[typeddict-item]
    if data.get("updatedAt") is not None:
        import capo_guardduty.types.timestamp

        out["updated_at"] = capo_guardduty.types.timestamp._deserialize_json(
            data["updatedAt"]
        )
    if data.get("organizationStatistics") is not None:
        import capo_guardduty.types.organization_statistics

        out["organization_statistics"] = (
            capo_guardduty.types.organization_statistics._deserialize_json(
                data["organizationStatistics"]
            )
        )
    return out
