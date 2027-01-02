"""Generated from Smithy shape ``com.amazonaws.resourcegroupstaggingapi#GetComplianceSummaryOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resource_groups_tagging_api.types.pagination_token
    import capo_resource_groups_tagging_api.types.summary_list


class GetComplianceSummaryOutput(TypedDict, closed=True):
    summary_list: NotRequired[
        "capo_resource_groups_tagging_api.types.summary_list.SummaryList"
    ]
    """<p>A table that shows counts of noncompliant resources.</p>"""
    pagination_token: NotRequired[
        "capo_resource_groups_tagging_api.types.pagination_token.PaginationToken"
    ]
    """<p>A string that indicates that there is more data available than this response contains. To receive the next part of the response, specify this response value as the <code>PaginationToken</code> value in the request for the next page.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetComplianceSummaryOutput:
    out: GetComplianceSummaryOutput = {}  # type: ignore[typeddict-item]
    if data.get("SummaryList") is not None:
        import capo_resource_groups_tagging_api.types.summary_list

        out["summary_list"] = (
            capo_resource_groups_tagging_api.types.summary_list._deserialize_aws_json_1_1(
                data["SummaryList"]
            )
        )
    if data.get("PaginationToken") is not None:
        out["pagination_token"] = data["PaginationToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> GetComplianceSummaryOutput:
    out: GetComplianceSummaryOutput = {}  # type: ignore[typeddict-item]
    if data.get("SummaryList") is not None:
        import capo_resource_groups_tagging_api.types.summary_list

        out["summary_list"] = (
            capo_resource_groups_tagging_api.types.summary_list._deserialize_cbor(
                data["SummaryList"]
            )
        )
    if data.get("PaginationToken") is not None:
        out["pagination_token"] = data["PaginationToken"]
    return out
