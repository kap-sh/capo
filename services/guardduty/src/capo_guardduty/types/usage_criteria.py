"""Generated from Smithy shape ``com.amazonaws.guardduty#UsageCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.account_ids
    import capo_guardduty.types.data_source_list
    import capo_guardduty.types.resource_list
    import capo_guardduty.types.usage_feature_list


class UsageCriteria(TypedDict, closed=True):
    account_ids: NotRequired["capo_guardduty.types.account_ids.AccountIds"]
    """<p>The account IDs to aggregate usage statistics from.</p>"""
    data_sources: NotRequired["capo_guardduty.types.data_source_list.DataSourceList"]
    """<p>The data sources to aggregate usage statistics from.</p>"""
    resources: NotRequired["capo_guardduty.types.resource_list.ResourceList"]
    """<p>The resources to aggregate usage statistics from. Only accepts exact resource names.</p>"""
    features: NotRequired["capo_guardduty.types.usage_feature_list.UsageFeatureList"]
    """<p>The features to aggregate usage statistics from.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UsageCriteria) -> dict:
    out: dict = {}
    if "account_ids" in value:
        import capo_guardduty.types.account_ids

        out["accountIds"] = capo_guardduty.types.account_ids._serialize_json(
            value["account_ids"]
        )
    if "data_sources" in value:
        import capo_guardduty.types.data_source_list

        out["dataSources"] = capo_guardduty.types.data_source_list._serialize_json(
            value["data_sources"]
        )
    if "resources" in value:
        import capo_guardduty.types.resource_list

        out["resources"] = capo_guardduty.types.resource_list._serialize_json(
            value["resources"]
        )
    if "features" in value:
        import capo_guardduty.types.usage_feature_list

        out["features"] = capo_guardduty.types.usage_feature_list._serialize_json(
            value["features"]
        )
    return out
