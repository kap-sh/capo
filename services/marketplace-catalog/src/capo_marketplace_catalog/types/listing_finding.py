"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ListingFinding``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.finding_description
    import capo_marketplace_catalog.types.listing_finding_status
    import capo_marketplace_catalog.types.recommendation_severity
    import capo_marketplace_catalog.types.recommended_action


class ListingFinding(TypedDict, closed=True):
    action: "capo_marketplace_catalog.types.recommended_action.RecommendedAction"
    """<p>What you should do to meet the criterion.</p>"""
    description: "capo_marketplace_catalog.types.finding_description.FindingDescription"
    """<p>What the criterion asks for. The text is the same for every listing. The reasoning for a specific listing is in the rationale of the alternatives.</p>"""
    severity: (
        "capo_marketplace_catalog.types.recommendation_severity.RecommendationSeverity"
    )
    """<p>How much the criterion blocks the listing. It is set on every row. For a row with a status of <code>PASS</code>, it is the weight of a criterion that is already met. Valid values are <code>BLOCKING</code> and <code>ADVISORY</code>.</p>"""
    status: "capo_marketplace_catalog.types.listing_finding_status.ListingFindingStatus"
    """<p>The result for the criterion. Valid values are:</p> <ul> <li> <p> <code>PASS</code> - The criterion is met and no action is needed.</p> </li> <li> <p> <code>FAIL</code> - The criterion isn't met or wasn't scored.</p> </li> </ul> <p>This value is different from the status of the content recommendation.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListingFinding) -> dict:
    out: dict = {}
    out["Action"] = value["action"]
    out["Description"] = value["description"]
    import capo_marketplace_catalog.types.recommendation_severity

    out["Severity"] = (
        capo_marketplace_catalog.types.recommendation_severity.serialize_json(
            value["severity"]
        )
    )
    import capo_marketplace_catalog.types.listing_finding_status

    out["Status"] = (
        capo_marketplace_catalog.types.listing_finding_status.serialize_json(
            value["status"]
        )
    )
    return out


def deserialize_json(data: dict) -> ListingFinding:
    out: ListingFinding = {}  # type: ignore[typeddict-item]
    if data.get("Action") is not None:
        out["action"] = data["Action"]
    else:
        out["action"] = ""
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    else:
        out["description"] = ""
    if data.get("Severity") is not None:
        import capo_marketplace_catalog.types.recommendation_severity

        out["severity"] = (
            capo_marketplace_catalog.types.recommendation_severity.deserialize_json(
                data["Severity"]
            )
        )
    else:
        import typing

        out["severity"] = typing.cast(
            "capo_marketplace_catalog.types.recommendation_severity.RecommendationSeverity",
            "",
        )
    if data.get("Status") is not None:
        import capo_marketplace_catalog.types.listing_finding_status

        out["status"] = (
            capo_marketplace_catalog.types.listing_finding_status.deserialize_json(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_marketplace_catalog.types.listing_finding_status.ListingFindingStatus",
            "",
        )
    return out
