"""Generated from Smithy shape ``com.amazonaws.devopsguru#AccountHealth``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.account_insight_health
    import capo_devops_guru.types.aws_account_id


class AccountHealth(TypedDict, closed=True):
    account_id: NotRequired["capo_devops_guru.types.aws_account_id.AwsAccountId"]
    """<p>The ID of the Amazon Web Services account. </p>"""
    insight: NotRequired[
        "capo_devops_guru.types.account_insight_health.AccountInsightHealth"
    ]
    """<p> Information about the health of the Amazon Web Services resources in your account, including the number of open proactive, open reactive insights, and the Mean Time to Recover (MTTR) of closed insights. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AccountHealth:
    out: AccountHealth = {}  # type: ignore[typeddict-item]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    if data.get("Insight") is not None:
        import capo_devops_guru.types.account_insight_health

        out["insight"] = (
            capo_devops_guru.types.account_insight_health._deserialize_json(
                data["Insight"]
            )
        )
    return out
