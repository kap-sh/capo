"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#GetRecoveryGroupReadinessSummaryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.__list_of_readiness_check_summary
    import capo_route53_recovery_readiness.types.__string
    import capo_route53_recovery_readiness.types.readiness


class GetRecoveryGroupReadinessSummaryResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_route53_recovery_readiness.types.__string.__string"]
    """<p>The token that identifies which batch of results you want to see.</p>"""
    readiness: NotRequired["capo_route53_recovery_readiness.types.readiness.Readiness"]
    """<p>The readiness status at a recovery group level.</p>"""
    readiness_checks: NotRequired[
        "capo_route53_recovery_readiness.types.__list_of_readiness_check_summary.__listOfReadinessCheckSummary"
    ]
    """<p>Summaries of the readiness checks for the recovery group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetRecoveryGroupReadinessSummaryResponse:
    out: GetRecoveryGroupReadinessSummaryResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("readiness") is not None:
        import capo_route53_recovery_readiness.types.readiness

        out["readiness"] = (
            capo_route53_recovery_readiness.types.readiness._deserialize_json(
                data["readiness"]
            )
        )
    if data.get("readinessChecks") is not None:
        import capo_route53_recovery_readiness.types.__list_of_readiness_check_summary

        out["readiness_checks"] = (
            capo_route53_recovery_readiness.types.__list_of_readiness_check_summary._deserialize_json(
                data["readinessChecks"]
            )
        )
    return out
