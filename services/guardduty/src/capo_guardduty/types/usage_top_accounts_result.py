"""Generated from Smithy shape ``com.amazonaws.guardduty#UsageTopAccountsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.usage_feature
    import capo_guardduty.types.usage_top_accounts_by_feature_list


class UsageTopAccountsResult(TypedDict, closed=True):
    feature: NotRequired["capo_guardduty.types.usage_feature.UsageFeature"]
    """<p>Features by which you can generate the usage statistics.</p> <p> <code>RDS_LOGIN_EVENTS</code> is currently not supported with <code>topAccountsByFeature</code>.</p>"""
    accounts: NotRequired[
        "capo_guardduty.types.usage_top_accounts_by_feature_list.UsageTopAccountsByFeatureList"
    ]
    """<p>The accounts that contributed to the total usage cost.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UsageTopAccountsResult:
    out: UsageTopAccountsResult = {}  # type: ignore[typeddict-item]
    if data.get("feature") is not None:
        import capo_guardduty.types.usage_feature

        out["feature"] = capo_guardduty.types.usage_feature._deserialize_json(
            data["feature"]
        )
    if data.get("accounts") is not None:
        import capo_guardduty.types.usage_top_accounts_by_feature_list

        out["accounts"] = (
            capo_guardduty.types.usage_top_accounts_by_feature_list._deserialize_json(
                data["accounts"]
            )
        )
    return out
