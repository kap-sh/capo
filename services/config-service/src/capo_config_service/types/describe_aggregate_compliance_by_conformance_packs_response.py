"""Generated from Smithy shape ``com.amazonaws.configservice#DescribeAggregateComplianceByConformancePacksResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.aggregate_compliance_by_conformance_pack_list
    import capo_config_service.types.next_token


class DescribeAggregateComplianceByConformancePacksResponse(TypedDict, closed=True):
    aggregate_compliance_by_conformance_packs: NotRequired[
        "capo_config_service.types.aggregate_compliance_by_conformance_pack_list.AggregateComplianceByConformancePackList"
    ]
    """<p>Returns the <code>AggregateComplianceByConformancePack</code> object.</p>"""
    next_token: NotRequired["capo_config_service.types.next_token.NextToken"]
    """<p>The <code>nextToken</code> string returned on a previous page that you use to get the next page of results in a paginated response.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> DescribeAggregateComplianceByConformancePacksResponse:
    out: DescribeAggregateComplianceByConformancePacksResponse = {}  # type: ignore[typeddict-item]
    if data.get("AggregateComplianceByConformancePacks") is not None:
        import capo_config_service.types.aggregate_compliance_by_conformance_pack_list

        out["aggregate_compliance_by_conformance_packs"] = (
            capo_config_service.types.aggregate_compliance_by_conformance_pack_list._deserialize_aws_json_1_1(
                data["AggregateComplianceByConformancePacks"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
