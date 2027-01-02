"""Generated from Smithy shape ``com.amazonaws.guardduty#MemberDataSourceConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.account_id
    import capo_guardduty.types.data_source_configurations_result
    import capo_guardduty.types.member_features_configurations_results


class MemberDataSourceConfiguration(TypedDict, closed=True):
    account_id: NotRequired["capo_guardduty.types.account_id.AccountId"]
    """<p>The account ID for the member account.</p>"""
    data_sources: NotRequired[
        "capo_guardduty.types.data_source_configurations_result.DataSourceConfigurationsResult"
    ]
    """<p>Contains information on the status of data sources for the account.</p>"""
    features: NotRequired[
        "capo_guardduty.types.member_features_configurations_results.MemberFeaturesConfigurationsResults"
    ]
    """<p>Contains information about the status of the features for the member account.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MemberDataSourceConfiguration:
    out: MemberDataSourceConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("dataSources") is not None:
        import capo_guardduty.types.data_source_configurations_result

        out["data_sources"] = (
            capo_guardduty.types.data_source_configurations_result._deserialize_json(
                data["dataSources"]
            )
        )
    if data.get("features") is not None:
        import capo_guardduty.types.member_features_configurations_results

        out["features"] = (
            capo_guardduty.types.member_features_configurations_results._deserialize_json(
                data["features"]
            )
        )
    return out
