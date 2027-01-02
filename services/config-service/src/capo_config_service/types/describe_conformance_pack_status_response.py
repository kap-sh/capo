"""Generated from Smithy shape ``com.amazonaws.configservice#DescribeConformancePackStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.conformance_pack_status_details_list
    import capo_config_service.types.next_token


class DescribeConformancePackStatusResponse(TypedDict, closed=True):
    conformance_pack_status_details: NotRequired[
        "capo_config_service.types.conformance_pack_status_details_list.ConformancePackStatusDetailsList"
    ]
    """<p>A list of <code>ConformancePackStatusDetail</code> objects.</p>"""
    next_token: NotRequired["capo_config_service.types.next_token.NextToken"]
    """<p>The <code>nextToken</code> string returned in a previous request that you use to request the next page of results in a paginated response.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeConformancePackStatusResponse:
    out: DescribeConformancePackStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("ConformancePackStatusDetails") is not None:
        import capo_config_service.types.conformance_pack_status_details_list

        out["conformance_pack_status_details"] = (
            capo_config_service.types.conformance_pack_status_details_list._deserialize_aws_json_1_1(
                data["ConformancePackStatusDetails"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
