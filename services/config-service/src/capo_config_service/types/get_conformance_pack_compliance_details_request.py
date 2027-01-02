"""Generated from Smithy shape ``com.amazonaws.configservice#GetConformancePackComplianceDetailsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.conformance_pack_evaluation_filters
    import capo_config_service.types.conformance_pack_name
    import capo_config_service.types.get_conformance_pack_compliance_details_limit
    import capo_config_service.types.next_token


class GetConformancePackComplianceDetailsRequest(TypedDict, closed=True):
    conformance_pack_name: (
        "capo_config_service.types.conformance_pack_name.ConformancePackName"
    )
    """<p>Name of the conformance pack.</p>"""
    filters: NotRequired[
        "capo_config_service.types.conformance_pack_evaluation_filters.ConformancePackEvaluationFilters"
    ]
    """<p>A <code>ConformancePackEvaluationFilters</code> object.</p>"""
    limit: NotRequired[
        "capo_config_service.types.get_conformance_pack_compliance_details_limit.GetConformancePackComplianceDetailsLimit"
    ]
    """<p>The maximum number of evaluation results returned on each page. If you do no specify a number, Config uses the default. The default is 100.</p>"""
    next_token: NotRequired["capo_config_service.types.next_token.NextToken"]
    """<p>The <code>nextToken</code> string returned in a previous request that you use to request the next page of results in a paginated response.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetConformancePackComplianceDetailsRequest) -> dict:
    out: dict = {}
    out["ConformancePackName"] = value["conformance_pack_name"]
    if "filters" in value:
        import capo_config_service.types.conformance_pack_evaluation_filters

        out["Filters"] = (
            capo_config_service.types.conformance_pack_evaluation_filters._serialize_aws_json_1_1(
                value["filters"]
            )
        )
    if "limit" in value:
        out["Limit"] = value["limit"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
