"""Generated from Smithy shape ``com.amazonaws.bedrock#ListCustomModelsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.custom_model_name
    import capo_bedrock.types.foundation_model_arn
    import capo_bedrock.types.max_results
    import capo_bedrock.types.model_arn
    import capo_bedrock.types.model_status
    import capo_bedrock.types.pagination_token
    import capo_bedrock.types.sort_models_by
    import capo_bedrock.types.sort_order
    import capo_bedrock.types.timestamp


class ListCustomModelsRequest(TypedDict, closed=True):
    creation_time_before: NotRequired["capo_bedrock.types.timestamp.Timestamp"]
    """<p>Return custom models created before the specified time. </p>"""
    creation_time_after: NotRequired["capo_bedrock.types.timestamp.Timestamp"]
    """<p>Return custom models created after the specified time. </p>"""
    name_contains: NotRequired["capo_bedrock.types.custom_model_name.CustomModelName"]
    """<p>Return custom models only if the job name contains these characters.</p>"""
    base_model_arn_equals: NotRequired["capo_bedrock.types.model_arn.ModelArn"]
    """<p>Return custom models only if the base model Amazon Resource Name (ARN) matches this parameter.</p>"""
    foundation_model_arn_equals: NotRequired[
        "capo_bedrock.types.foundation_model_arn.FoundationModelArn"
    ]
    """<p>Return custom models only if the foundation model Amazon Resource Name (ARN) matches this parameter.</p>"""
    max_results: NotRequired["capo_bedrock.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the <code>nextToken</code> field when making another request to return the next batch of results.</p>"""
    next_token: NotRequired["capo_bedrock.types.pagination_token.PaginationToken"]
    """<p>If the total number of results is greater than the <code>maxResults</code> value provided in the request, enter the token returned in the <code>nextToken</code> field in the response in this field to return the next batch of results.</p>"""
    sort_by: NotRequired["capo_bedrock.types.sort_models_by.SortModelsBy"]
    """<p>The field to sort by in the returned list of models.</p>"""
    sort_order: NotRequired["capo_bedrock.types.sort_order.SortOrder"]
    """<p>The sort order of the results.</p>"""
    is_owned: NotRequired["bool"]
    """<p>Return custom models depending on if the current account owns them (<code>true</code>) or if they were shared with the current account (<code>false</code>).</p>"""
    model_status: NotRequired["capo_bedrock.types.model_status.ModelStatus"]
    """<p>The status of them model to filter results by. Possible values include:</p> <ul> <li> <p> <code>Creating</code> - Include only models that are currently being created and validated.</p> </li> <li> <p> <code>Active</code> - Include only models that have been successfully created and are ready for use.</p> </li> <li> <p> <code>Failed</code> - Include only models where the creation process failed.</p> </li> </ul> <p>If you don't specify a status, the API returns models in all states.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListCustomModelsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListCustomModelsRequest:
    out: ListCustomModelsRequest = {}  # type: ignore[typeddict-item]
    if data.get("creationTimeBefore") is not None:
        import capo_bedrock.types.timestamp

        out["creation_time_before"] = capo_bedrock.types.timestamp.deserialize_json(
            data["creationTimeBefore"]
        )
    if data.get("creationTimeAfter") is not None:
        import capo_bedrock.types.timestamp

        out["creation_time_after"] = capo_bedrock.types.timestamp.deserialize_json(
            data["creationTimeAfter"]
        )
    if data.get("nameContains") is not None:
        out["name_contains"] = data["nameContains"]
    if data.get("baseModelArnEquals") is not None:
        out["base_model_arn_equals"] = data["baseModelArnEquals"]
    if data.get("foundationModelArnEquals") is not None:
        out["foundation_model_arn_equals"] = data["foundationModelArnEquals"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("sortBy") is not None:
        import capo_bedrock.types.sort_models_by

        out["sort_by"] = capo_bedrock.types.sort_models_by.deserialize_json(
            data["sortBy"]
        )
    if data.get("sortOrder") is not None:
        import capo_bedrock.types.sort_order

        out["sort_order"] = capo_bedrock.types.sort_order.deserialize_json(
            data["sortOrder"]
        )
    if data.get("isOwned") is not None:
        out["is_owned"] = data["isOwned"]
    if data.get("modelStatus") is not None:
        import capo_bedrock.types.model_status

        out["model_status"] = capo_bedrock.types.model_status.deserialize_json(
            data["modelStatus"]
        )
    return out
