"""Generated from Smithy shape ``com.amazonaws.assurance#AccountOutcome``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.account_findings_summary
    import capo_assurance.types.aws_account_id


class AccountOutcome(TypedDict, closed=True):
    account_id: NotRequired["capo_assurance.types.aws_account_id.AwsAccountId"]
    """<p>The AWS account the outcome belongs to.</p>"""
    outcome_percentage: NotRequired["float"]
    """<p>The per-account compliance score.</p>"""
    findings_summary: NotRequired[
        "capo_assurance.types.account_findings_summary.AccountFindingsSummary"
    ]
    """<p>A summary of the findings.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AccountOutcome) -> dict:
    out: dict = {}
    if "account_id" in value:
        out["accountId"] = value["account_id"]
    if "outcome_percentage" in value:
        out["outcomePercentage"] = value["outcome_percentage"]
    if "findings_summary" in value:
        out["findingsSummary"] = value["findings_summary"]
    return out


def deserialize_cbor(data: dict) -> AccountOutcome:
    out: AccountOutcome = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("outcomePercentage") is not None:
        out["outcome_percentage"] = float(data["outcomePercentage"])
    if data.get("findingsSummary") is not None:
        out["findings_summary"] = data["findingsSummary"]
    return out


def redact_sensitive(value: AccountOutcome) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "findings_summary" in value:
        out["findings_summary"] = "*** Sensitive Data Redacted ***"
    return out
