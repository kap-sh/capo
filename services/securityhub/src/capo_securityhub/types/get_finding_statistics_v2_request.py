"""Generated from Smithy shape ``com.amazonaws.securityhub#GetFindingStatisticsV2Request``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.finding_scopes
    import capo_securityhub.types.group_by_rules
    import capo_securityhub.types.max_statistic_results
    import capo_securityhub.types.sort_order


class GetFindingStatisticsV2Request(TypedDict, closed=True):
    group_by_rules: NotRequired["capo_securityhub.types.group_by_rules.GroupByRules"]
    """<p>Specifies how security findings should be aggregated and organized in the statistical analysis. It can accept up to 5 <code>groupBy</code> fields in a single call.</p>"""
    scopes: NotRequired["capo_securityhub.types.finding_scopes.FindingScopes"]
    """<p>Limits the results to findings from specific organizational units or from the delegated administrator's organization. Only the delegated administrator account can use this parameter. Other accounts receive an <code>AccessDeniedException</code>.</p> <p>This parameter is optional. If you omit it, the delegated administrator sees statistics from all accounts across the entire organization. Other accounts see only statistics for their own findings.</p> <p>You can specify up to 10 entries in <code>Scopes.AwsOrganizations</code>. If multiple entries are specified, the entries are combined using OR logic.</p>"""
    sort_order: NotRequired["capo_securityhub.types.sort_order.SortOrder"]
    """<p>Orders the aggregation count in descending or ascending order. Descending order is the default.</p>"""
    max_statistic_results: NotRequired[
        "capo_securityhub.types.max_statistic_results.MaxStatisticResults"
    ]
    """<p>The maximum number of results to be returned.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetFindingStatisticsV2Request) -> dict:
    out: dict = {}
    if "group_by_rules" in value:
        import capo_securityhub.types.group_by_rules

        out["GroupByRules"] = capo_securityhub.types.group_by_rules._serialize_json(
            value["group_by_rules"]
        )
    if "scopes" in value:
        import capo_securityhub.types.finding_scopes

        out["Scopes"] = capo_securityhub.types.finding_scopes._serialize_json(
            value["scopes"]
        )
    if "sort_order" in value:
        import capo_securityhub.types.sort_order

        out["SortOrder"] = capo_securityhub.types.sort_order._serialize_json(
            value["sort_order"]
        )
    if "max_statistic_results" in value:
        out["MaxStatisticResults"] = value["max_statistic_results"]
    return out
