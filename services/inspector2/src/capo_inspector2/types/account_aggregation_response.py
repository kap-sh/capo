"""Generated from Smithy shape ``com.amazonaws.inspector2#AccountAggregationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.account_id
    import capo_inspector2.types.severity_counts


class AccountAggregationResponse(TypedDict, closed=True):
    account_id: NotRequired["capo_inspector2.types.account_id.AccountId"]
    """<p>The Amazon Web Services account ID.</p>"""
    severity_counts: NotRequired["capo_inspector2.types.severity_counts.SeverityCounts"]
    """<p>The number of findings by severity.</p>"""
    exploit_available_count: NotRequired["int"]
    """<p> The number of findings that have an exploit available. </p>"""
    fix_available_count: NotRequired["int"]
    """<p> Details about the number of fixes. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AccountAggregationResponse:
    out: AccountAggregationResponse = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("severityCounts") is not None:
        import capo_inspector2.types.severity_counts

        out["severity_counts"] = (
            capo_inspector2.types.severity_counts._deserialize_json(
                data["severityCounts"]
            )
        )
    if data.get("exploitAvailableCount") is not None:
        out["exploit_available_count"] = data["exploitAvailableCount"]
    if data.get("fixAvailableCount") is not None:
        out["fix_available_count"] = data["fixAvailableCount"]
    return out
