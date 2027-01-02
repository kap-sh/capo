"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#ListElasticsearchVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.elasticsearch_version_list
    import capo_elasticsearch_service.types.next_token


class ListElasticsearchVersionsResponse(TypedDict, closed=True):
    elasticsearch_versions: NotRequired[
        "capo_elasticsearch_service.types.elasticsearch_version_list.ElasticsearchVersionList"
    ]
    next_token: NotRequired["capo_elasticsearch_service.types.next_token.NextToken"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListElasticsearchVersionsResponse:
    out: ListElasticsearchVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ElasticsearchVersions") is not None:
        import capo_elasticsearch_service.types.elasticsearch_version_list

        out["elasticsearch_versions"] = (
            capo_elasticsearch_service.types.elasticsearch_version_list._deserialize_json(
                data["ElasticsearchVersions"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
