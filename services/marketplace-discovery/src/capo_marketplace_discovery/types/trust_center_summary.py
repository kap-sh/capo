"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#TrustCenterSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.non_negative_count
    import capo_marketplace_discovery.types.trust_center_certification_summary_list
    import capo_marketplace_discovery.types.trust_center_source_summary_list


class TrustCenterSummary(TypedDict, closed=True):
    source_summaries: "capo_marketplace_discovery.types.trust_center_source_summary_list.TrustCenterSourceSummaryList"
    """<p>Trust center source summaries associated with the listing.</p>"""
    certification_summaries: "capo_marketplace_discovery.types.trust_center_certification_summary_list.TrustCenterCertificationSummaryList"
    """<p>A subset of certifications associated with the listing, selected by importance.</p>"""
    total_certification_count: (
        "capo_marketplace_discovery.types.non_negative_count.NonNegativeCount"
    )
    """<p>The total number of distinct certifications associated with the listing, including certifications omitted from <code>certificationSummaries</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: TrustCenterSummary) -> dict:
    out: dict = {}
    import capo_marketplace_discovery.types.trust_center_source_summary_list

    out["sourceSummaries"] = (
        capo_marketplace_discovery.types.trust_center_source_summary_list.serialize_json(
            value["source_summaries"]
        )
    )
    import capo_marketplace_discovery.types.trust_center_certification_summary_list

    out["certificationSummaries"] = (
        capo_marketplace_discovery.types.trust_center_certification_summary_list.serialize_json(
            value["certification_summaries"]
        )
    )
    out["totalCertificationCount"] = value["total_certification_count"]
    return out


def deserialize_json(data: dict) -> TrustCenterSummary:
    out: TrustCenterSummary = {}  # type: ignore[typeddict-item]
    if data.get("sourceSummaries") is not None:
        import capo_marketplace_discovery.types.trust_center_source_summary_list

        out["source_summaries"] = (
            capo_marketplace_discovery.types.trust_center_source_summary_list.deserialize_json(
                data["sourceSummaries"]
            )
        )
    else:
        out["source_summaries"] = []
    if data.get("certificationSummaries") is not None:
        import capo_marketplace_discovery.types.trust_center_certification_summary_list

        out["certification_summaries"] = (
            capo_marketplace_discovery.types.trust_center_certification_summary_list.deserialize_json(
                data["certificationSummaries"]
            )
        )
    else:
        out["certification_summaries"] = []
    if data.get("totalCertificationCount") is not None:
        out["total_certification_count"] = data["totalCertificationCount"]
    else:
        out["total_certification_count"] = 0
    return out
