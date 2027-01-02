"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#CompatibleVersionsMap``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.elasticsearch_version_list
    import capo_elasticsearch_service.types.elasticsearch_version_string


class CompatibleVersionsMap(TypedDict, closed=True):
    source_version: NotRequired[
        "capo_elasticsearch_service.types.elasticsearch_version_string.ElasticsearchVersionString"
    ]
    """<p>The current version of Elasticsearch on which a domain is.</p>"""
    target_versions: NotRequired[
        "capo_elasticsearch_service.types.elasticsearch_version_list.ElasticsearchVersionList"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CompatibleVersionsMap:
    out: CompatibleVersionsMap = {}  # type: ignore[typeddict-item]
    if data.get("SourceVersion") is not None:
        out["source_version"] = data["SourceVersion"]
    if data.get("TargetVersions") is not None:
        import capo_elasticsearch_service.types.elasticsearch_version_list

        out["target_versions"] = (
            capo_elasticsearch_service.types.elasticsearch_version_list._deserialize_json(
                data["TargetVersions"]
            )
        )
    return out
