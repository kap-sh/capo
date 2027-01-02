"""Generated from Smithy shape ``com.amazonaws.securityhub#Insight``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.aws_security_finding_filters
    import capo_securityhub.types.non_empty_string


class Insight(TypedDict, closed=True):
    insight_arn: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The ARN of a Security Hub CSPM insight.</p>"""
    name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The name of a Security Hub CSPM insight.</p>"""
    filters: NotRequired[
        "capo_securityhub.types.aws_security_finding_filters.AwsSecurityFindingFilters"
    ]
    """<p>One or more attributes used to filter the findings included in the insight. You can filter by up to ten finding attributes. For each attribute, you can provide up to 20 filter values. The insight only includes findings that match the criteria defined in the filters.</p>"""
    group_by_attribute: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The grouping attribute for the insight's findings. Indicates how to group the matching findings, and identifies the type of item that the insight applies to. For example, if an insight is grouped by resource identifier, then the insight produces a list of resource identifiers.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Insight:
    out: Insight = {}  # type: ignore[typeddict-item]
    if data.get("InsightArn") is not None:
        out["insight_arn"] = data["InsightArn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Filters") is not None:
        import capo_securityhub.types.aws_security_finding_filters

        out["filters"] = (
            capo_securityhub.types.aws_security_finding_filters._deserialize_json(
                data["Filters"]
            )
        )
    if data.get("GroupByAttribute") is not None:
        out["group_by_attribute"] = data["GroupByAttribute"]
    return out
