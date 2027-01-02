"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#ElasticsearchVersionStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_elasticsearch_service.errors import DeserializationError

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.elasticsearch_version_string
    import capo_elasticsearch_service.types.option_status


class ElasticsearchVersionStatus(TypedDict, closed=True):
    options: "capo_elasticsearch_service.types.elasticsearch_version_string.ElasticsearchVersionString"
    """<p> Specifies the Elasticsearch version for the specified Elasticsearch domain.</p>"""
    status: "capo_elasticsearch_service.types.option_status.OptionStatus"
    """<p> Specifies the status of the Elasticsearch version options for the specified Elasticsearch domain.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ElasticsearchVersionStatus:
    out: ElasticsearchVersionStatus = {}  # type: ignore[typeddict-item]
    if data.get("Options") is not None:
        out["options"] = data["Options"]
    else:
        out["options"] = ""
    if data.get("Status") is not None:
        import capo_elasticsearch_service.types.option_status

        out["status"] = (
            capo_elasticsearch_service.types.option_status._deserialize_json(
                data["Status"]
            )
        )
    else:
        raise DeserializationError("ElasticsearchVersionStatus.status required")
    return out
