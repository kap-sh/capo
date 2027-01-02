"""Generated from Smithy shape ``com.amazonaws.applicationinsights#ListWorkloadsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_insights.types.pagination_token
    import capo_application_insights.types.workload_list


class ListWorkloadsResponse(TypedDict, closed=True):
    workload_list: NotRequired[
        "capo_application_insights.types.workload_list.WorkloadList"
    ]
    """<p>The list of workloads.</p>"""
    next_token: NotRequired[
        "capo_application_insights.types.pagination_token.PaginationToken"
    ]
    """<p>The token to request the next page of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListWorkloadsResponse:
    out: ListWorkloadsResponse = {}  # type: ignore[typeddict-item]
    if data.get("WorkloadList") is not None:
        import capo_application_insights.types.workload_list

        out["workload_list"] = (
            capo_application_insights.types.workload_list._deserialize_aws_json_1_1(
                data["WorkloadList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListWorkloadsResponse:
    out: ListWorkloadsResponse = {}  # type: ignore[typeddict-item]
    if data.get("WorkloadList") is not None:
        import capo_application_insights.types.workload_list

        out["workload_list"] = (
            capo_application_insights.types.workload_list._deserialize_cbor(
                data["WorkloadList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
