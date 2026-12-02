"""Generated from Smithy shape ``com.amazonaws.assurance#OrganizationSummary``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.account_outcome_list


class OrganizationSummary(TypedDict, closed=True):
    total_accounts: NotRequired["int"]
    """<p>The total number of member accounts included in the assessment.</p>"""
    evaluated_accounts: NotRequired["int"]
    """<p>The number of evaluated member accounts, whether they completed or failed. Together with <code>totalAccounts</code>, this value shows assessment progress. Equals <code>totalAccounts</code> when the assessment finalizes.</p>"""
    passed_count: NotRequired["int"]
    """<p>The accounts whose score was exactly 100.</p>"""
    failed_count: NotRequired["int"]
    """<p>The accounts whose score was exactly 0.</p>"""
    partially_passed_count: NotRequired["int"]
    """<p>The accounts scoring strictly between 0 and 100.</p>"""
    not_applicable_count: NotRequired["int"]
    """<p>The accounts excluded from the score because the control did not apply (no in-scope resources).</p>"""
    failed_run_count: NotRequired["int"]
    """<p>The accounts for which the assessment run failed before producing an outcome. These accounts are excluded from the score.</p>"""
    lowest_scoring_accounts: NotRequired[
        "capo_assurance.types.account_outcome_list.AccountOutcomeList"
    ]
    """<p>The lowest-scoring accounts, ascending by score, at most 5.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: OrganizationSummary) -> dict:
    out: dict = {}
    if "total_accounts" in value:
        out["totalAccounts"] = value["total_accounts"]
    if "evaluated_accounts" in value:
        out["evaluatedAccounts"] = value["evaluated_accounts"]
    if "passed_count" in value:
        out["passedCount"] = value["passed_count"]
    if "failed_count" in value:
        out["failedCount"] = value["failed_count"]
    if "partially_passed_count" in value:
        out["partiallyPassedCount"] = value["partially_passed_count"]
    if "not_applicable_count" in value:
        out["notApplicableCount"] = value["not_applicable_count"]
    if "failed_run_count" in value:
        out["failedRunCount"] = value["failed_run_count"]
    if "lowest_scoring_accounts" in value:
        import capo_assurance.types.account_outcome_list

        out["lowestScoringAccounts"] = (
            capo_assurance.types.account_outcome_list.serialize_cbor(
                value["lowest_scoring_accounts"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> OrganizationSummary:
    out: OrganizationSummary = {}  # type: ignore[typeddict-item]
    if data.get("totalAccounts") is not None:
        out["total_accounts"] = data["totalAccounts"]
    if data.get("evaluatedAccounts") is not None:
        out["evaluated_accounts"] = data["evaluatedAccounts"]
    if data.get("passedCount") is not None:
        out["passed_count"] = data["passedCount"]
    if data.get("failedCount") is not None:
        out["failed_count"] = data["failedCount"]
    if data.get("partiallyPassedCount") is not None:
        out["partially_passed_count"] = data["partiallyPassedCount"]
    if data.get("notApplicableCount") is not None:
        out["not_applicable_count"] = data["notApplicableCount"]
    if data.get("failedRunCount") is not None:
        out["failed_run_count"] = data["failedRunCount"]
    if data.get("lowestScoringAccounts") is not None:
        import capo_assurance.types.account_outcome_list

        out["lowest_scoring_accounts"] = (
            capo_assurance.types.account_outcome_list.deserialize_cbor(
                data["lowestScoringAccounts"]
            )
        )
    return out


def redact_sensitive(value: OrganizationSummary) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "lowest_scoring_accounts" in value:
        import capo_assurance.types.account_outcome_list

        out["lowest_scoring_accounts"] = (
            capo_assurance.types.account_outcome_list.redact_sensitive(
                value["lowest_scoring_accounts"]
            )
        )
    return out
