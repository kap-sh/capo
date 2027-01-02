"""Generated from Smithy shape ``com.amazonaws.guardduty#AccountAnalysis``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.account_affected_resources
    import capo_guardduty.types.findings_summary
    import capo_guardduty.types.tactic_coverages


class AccountAnalysis(TypedDict, closed=True):
    findings_summary: NotRequired[
        "capo_guardduty.types.findings_summary.FindingsSummary"
    ]
    """<p>A summary of the findings in the account.</p>"""
    tactic_coverage: NotRequired[
        "capo_guardduty.types.tactic_coverages.TacticCoverages"
    ]
    """<p>The findings in the account, mapped to MITRE ATT&amp;CK tactics and techniques.</p>"""
    affected_resources: NotRequired[
        "capo_guardduty.types.account_affected_resources.AccountAffectedResources"
    ]
    """<p>The resources in the account that are associated with findings.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AccountAnalysis:
    out: AccountAnalysis = {}  # type: ignore[typeddict-item]
    if data.get("findingsSummary") is not None:
        import capo_guardduty.types.findings_summary

        out["findings_summary"] = (
            capo_guardduty.types.findings_summary._deserialize_json(
                data["findingsSummary"]
            )
        )
    if data.get("tacticCoverage") is not None:
        import capo_guardduty.types.tactic_coverages

        out["tactic_coverage"] = (
            capo_guardduty.types.tactic_coverages._deserialize_json(
                data["tacticCoverage"]
            )
        )
    if data.get("affectedResources") is not None:
        import capo_guardduty.types.account_affected_resources

        out["affected_resources"] = (
            capo_guardduty.types.account_affected_resources._deserialize_json(
                data["affectedResources"]
            )
        )
    return out
