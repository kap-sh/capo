"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#FindingAggregationAccountDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_accessanalyzer.types.finding_aggregation_account_details_map


class FindingAggregationAccountDetails(TypedDict, closed=True):
    account: NotRequired["str"]
    """<p>The ID of the Amazon Web Services account for which unused access finding details are provided.</p>"""
    number_of_active_findings: NotRequired["int"]
    """<p>The number of active unused access findings for the specified Amazon Web Services account.</p>"""
    details: NotRequired[
        "capo_accessanalyzer.types.finding_aggregation_account_details_map.FindingAggregationAccountDetailsMap"
    ]
    """<p>Provides the number of active findings for each type of unused access for the specified Amazon Web Services account.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FindingAggregationAccountDetails:
    out: FindingAggregationAccountDetails = {}  # type: ignore[typeddict-item]
    if data.get("account") is not None:
        out["account"] = data["account"]
    if data.get("numberOfActiveFindings") is not None:
        out["number_of_active_findings"] = data["numberOfActiveFindings"]
    if data.get("details") is not None:
        import capo_accessanalyzer.types.finding_aggregation_account_details_map

        out["details"] = (
            capo_accessanalyzer.types.finding_aggregation_account_details_map._deserialize_json(
                data["details"]
            )
        )
    return out
