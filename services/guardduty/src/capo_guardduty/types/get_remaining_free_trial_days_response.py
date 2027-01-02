"""Generated from Smithy shape ``com.amazonaws.guardduty#GetRemainingFreeTrialDaysResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.account_free_trial_infos
    import capo_guardduty.types.unprocessed_accounts


class GetRemainingFreeTrialDaysResponse(TypedDict, closed=True):
    accounts: NotRequired[
        "capo_guardduty.types.account_free_trial_infos.AccountFreeTrialInfos"
    ]
    """<p>The member accounts which were included in a request and were processed successfully.</p>"""
    unprocessed_accounts: NotRequired[
        "capo_guardduty.types.unprocessed_accounts.UnprocessedAccounts"
    ]
    """<p>The member account that was included in a request but for which the request could not be processed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetRemainingFreeTrialDaysResponse:
    out: GetRemainingFreeTrialDaysResponse = {}  # type: ignore[typeddict-item]
    if data.get("accounts") is not None:
        import capo_guardduty.types.account_free_trial_infos

        out["accounts"] = (
            capo_guardduty.types.account_free_trial_infos._deserialize_json(
                data["accounts"]
            )
        )
    if data.get("unprocessedAccounts") is not None:
        import capo_guardduty.types.unprocessed_accounts

        out["unprocessed_accounts"] = (
            capo_guardduty.types.unprocessed_accounts._deserialize_json(
                data["unprocessedAccounts"]
            )
        )
    return out
