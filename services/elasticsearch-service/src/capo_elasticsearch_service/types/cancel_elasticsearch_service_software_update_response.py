"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#CancelElasticsearchServiceSoftwareUpdateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.service_software_options


class CancelElasticsearchServiceSoftwareUpdateResponse(TypedDict, closed=True):
    service_software_options: NotRequired[
        "capo_elasticsearch_service.types.service_software_options.ServiceSoftwareOptions"
    ]
    """<p>The current status of the Elasticsearch service software update.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CancelElasticsearchServiceSoftwareUpdateResponse:
    out: CancelElasticsearchServiceSoftwareUpdateResponse = {}  # type: ignore[typeddict-item]
    if data.get("ServiceSoftwareOptions") is not None:
        import capo_elasticsearch_service.types.service_software_options

        out["service_software_options"] = (
            capo_elasticsearch_service.types.service_software_options._deserialize_json(
                data["ServiceSoftwareOptions"]
            )
        )
    return out
