"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#ListElasticsearchInstanceTypesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.elasticsearch_instance_type_list
    import capo_elasticsearch_service.types.next_token


class ListElasticsearchInstanceTypesResponse(TypedDict, closed=True):
    elasticsearch_instance_types: NotRequired[
        "capo_elasticsearch_service.types.elasticsearch_instance_type_list.ElasticsearchInstanceTypeList"
    ]
    """<p> List of instance types supported by Amazon Elasticsearch service for given <code> <a>ElasticsearchVersion</a> </code> </p>"""
    next_token: NotRequired["capo_elasticsearch_service.types.next_token.NextToken"]
    """<p>In case if there are more results available NextToken would be present, make further request to the same API with received NextToken to paginate remaining results. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListElasticsearchInstanceTypesResponse:
    out: ListElasticsearchInstanceTypesResponse = {}  # type: ignore[typeddict-item]
    if data.get("ElasticsearchInstanceTypes") is not None:
        import capo_elasticsearch_service.types.elasticsearch_instance_type_list

        out["elasticsearch_instance_types"] = (
            capo_elasticsearch_service.types.elasticsearch_instance_type_list._deserialize_json(
                data["ElasticsearchInstanceTypes"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
