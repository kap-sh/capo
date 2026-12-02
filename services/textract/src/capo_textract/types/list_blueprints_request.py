"""Generated from Smithy shape ``com.amazonaws.textract#ListBlueprintsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.blueprint_arn
    import capo_textract.types.intelligence_pagination_token
    import capo_textract.types.max_results
    import capo_textract.types.project_filter
    import capo_textract.types.resource_owner


class ListBlueprintsRequest(TypedDict, closed=True):
    max_results: NotRequired["capo_textract.types.max_results.MaxResults"]
    """<p>The maximum number of blueprints to return in each page of results. If you don't specify a value, the service selects a default page size. Use the <code>NextToken</code> value in the response to retrieve any remaining results.</p>"""
    next_token: NotRequired[
        "capo_textract.types.intelligence_pagination_token.IntelligencePaginationToken"
    ]
    """<p>A pagination token returned from a previous call to <code>ListBlueprints</code>. Use it to retrieve the next page of results.</p>"""
    blueprint_arn: NotRequired["capo_textract.types.blueprint_arn.BlueprintArn"]
    """<p>The Amazon Resource Name (ARN) of a blueprint to filter the results by.</p>"""
    project_filter: NotRequired["capo_textract.types.project_filter.ProjectFilter"]
    """<p>A filter that limits the results to blueprints associated with the specified project.</p>"""
    resource_owner: NotRequired["capo_textract.types.resource_owner.ResourceOwner"]
    """<p>A filter that limits the results to blueprints owned by your account or to blueprints provided by Amazon Textract.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListBlueprintsRequest) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "blueprint_arn" in value:
        out["BlueprintArn"] = value["blueprint_arn"]
    if "project_filter" in value:
        import capo_textract.types.project_filter

        out["ProjectFilter"] = (
            capo_textract.types.project_filter.serialize_aws_json_1_1(
                value["project_filter"]
            )
        )
    if "resource_owner" in value:
        import capo_textract.types.resource_owner

        out["ResourceOwner"] = (
            capo_textract.types.resource_owner.serialize_aws_json_1_1(
                value["resource_owner"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> ListBlueprintsRequest:
    out: ListBlueprintsRequest = {}  # type: ignore[typeddict-item]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("BlueprintArn") is not None:
        out["blueprint_arn"] = data["BlueprintArn"]
    if data.get("ProjectFilter") is not None:
        import capo_textract.types.project_filter

        out["project_filter"] = (
            capo_textract.types.project_filter.deserialize_aws_json_1_1(
                data["ProjectFilter"]
            )
        )
    if data.get("ResourceOwner") is not None:
        import capo_textract.types.resource_owner

        out["resource_owner"] = (
            capo_textract.types.resource_owner.deserialize_aws_json_1_1(
                data["ResourceOwner"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListBlueprintsRequest) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "blueprint_arn" in value:
        out["BlueprintArn"] = value["blueprint_arn"]
    if "project_filter" in value:
        import capo_textract.types.project_filter

        out["ProjectFilter"] = capo_textract.types.project_filter.serialize_cbor(
            value["project_filter"]
        )
    if "resource_owner" in value:
        import capo_textract.types.resource_owner

        out["ResourceOwner"] = capo_textract.types.resource_owner.serialize_cbor(
            value["resource_owner"]
        )
    return out


def deserialize_cbor(data: dict) -> ListBlueprintsRequest:
    out: ListBlueprintsRequest = {}  # type: ignore[typeddict-item]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("BlueprintArn") is not None:
        out["blueprint_arn"] = data["BlueprintArn"]
    if data.get("ProjectFilter") is not None:
        import capo_textract.types.project_filter

        out["project_filter"] = capo_textract.types.project_filter.deserialize_cbor(
            data["ProjectFilter"]
        )
    if data.get("ResourceOwner") is not None:
        import capo_textract.types.resource_owner

        out["resource_owner"] = capo_textract.types.resource_owner.deserialize_cbor(
            data["ResourceOwner"]
        )
    return out
