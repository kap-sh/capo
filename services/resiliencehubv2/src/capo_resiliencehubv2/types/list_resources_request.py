"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ListResourcesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.arn
    import capo_resiliencehubv2.types.aws_region
    import capo_resiliencehubv2.types.entity_id
    import capo_resiliencehubv2.types.max_results
    import capo_resiliencehubv2.types.next_token
    import capo_resiliencehubv2.types.resource_type_filter_list


class ListResourcesRequest(TypedDict, closed=True):
    service_arn: "capo_resiliencehubv2.types.arn.Arn"
    service_function_id: NotRequired["capo_resiliencehubv2.types.entity_id.EntityId"]
    """<p>Filter resources by service function identifier.</p>"""
    aws_region: NotRequired["capo_resiliencehubv2.types.aws_region.AwsRegion"]
    """<p>Filter resources by AWS Region.</p>"""
    resource_types: NotRequired[
        "capo_resiliencehubv2.types.resource_type_filter_list.ResourceTypeFilterList"
    ]
    """<p>The CloudFormation resource types to include in the response.</p>"""
    billable: NotRequired["bool"]
    """<p>Specifies whether to filter non-billable resources. When true (the default), the operation returns only billable resources.</p>"""
    max_results: NotRequired["capo_resiliencehubv2.types.max_results.MaxResults"]
    next_token: NotRequired["capo_resiliencehubv2.types.next_token.NextToken"]


# --- restJson1 ser/de ---
def serialize_json(value: ListResourcesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListResourcesRequest:
    out: ListResourcesRequest = {}  # type: ignore[typeddict-item]
    if data.get("serviceArn") is not None:
        out["service_arn"] = data["serviceArn"]
    else:
        out["service_arn"] = ""
    if data.get("serviceFunctionId") is not None:
        out["service_function_id"] = data["serviceFunctionId"]
    if data.get("awsRegion") is not None:
        out["aws_region"] = data["awsRegion"]
    if data.get("resourceTypes") is not None:
        import capo_resiliencehubv2.types.resource_type_filter_list

        out["resource_types"] = (
            capo_resiliencehubv2.types.resource_type_filter_list.deserialize_json(
                data["resourceTypes"]
            )
        )
    if data.get("billable") is not None:
        out["billable"] = data["billable"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
