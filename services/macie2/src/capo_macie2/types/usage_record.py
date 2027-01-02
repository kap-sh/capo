"""Generated from Smithy shape ``com.amazonaws.macie2#UsageRecord``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__list_of_usage_by_account
    import capo_macie2.types.__string
    import capo_macie2.types.__timestamp_iso8601


class UsageRecord(TypedDict, closed=True):
    account_id: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The unique identifier for the Amazon Web Services account that the data applies to.</p>"""
    automated_discovery_free_trial_start_date: NotRequired[
        "capo_macie2.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The date and time, in UTC and extended ISO 8601 format, when the free trial of automated sensitive data discovery started for the account. This value is null if automated sensitive data discovery hasn't been enabled for the account.</p>"""
    free_trial_start_date: NotRequired[
        "capo_macie2.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The date and time, in UTC and extended ISO 8601 format, when the Amazon Macie free trial started for the account.</p>"""
    usage: NotRequired[
        "capo_macie2.types.__list_of_usage_by_account.__listOfUsageByAccount"
    ]
    """<p>An array of objects that contains usage data and quotas for the account. Each object contains the data for a specific usage metric and the corresponding quota.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UsageRecord:
    out: UsageRecord = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("automatedDiscoveryFreeTrialStartDate") is not None:
        import capo_macie2.types.__timestamp_iso8601

        out["automated_discovery_free_trial_start_date"] = (
            capo_macie2.types.__timestamp_iso8601._deserialize_json(
                data["automatedDiscoveryFreeTrialStartDate"]
            )
        )
    if data.get("freeTrialStartDate") is not None:
        import capo_macie2.types.__timestamp_iso8601

        out["free_trial_start_date"] = (
            capo_macie2.types.__timestamp_iso8601._deserialize_json(
                data["freeTrialStartDate"]
            )
        )
    if data.get("usage") is not None:
        import capo_macie2.types.__list_of_usage_by_account

        out["usage"] = capo_macie2.types.__list_of_usage_by_account._deserialize_json(
            data["usage"]
        )
    return out
