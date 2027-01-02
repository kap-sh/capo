"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#DomainEndpointOptionsStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_elasticsearch_service.errors import DeserializationError

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.domain_endpoint_options
    import capo_elasticsearch_service.types.option_status


class DomainEndpointOptionsStatus(TypedDict, closed=True):
    options: (
        "capo_elasticsearch_service.types.domain_endpoint_options.DomainEndpointOptions"
    )
    """<p>Options to configure endpoint for the Elasticsearch domain.</p>"""
    status: "capo_elasticsearch_service.types.option_status.OptionStatus"
    """<p>The status of the endpoint options for the Elasticsearch domain. See <code>OptionStatus</code> for the status information that's included. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DomainEndpointOptionsStatus:
    out: DomainEndpointOptionsStatus = {}  # type: ignore[typeddict-item]
    if data.get("Options") is not None:
        import capo_elasticsearch_service.types.domain_endpoint_options

        out["options"] = (
            capo_elasticsearch_service.types.domain_endpoint_options._deserialize_json(
                data["Options"]
            )
        )
    else:
        raise DeserializationError("DomainEndpointOptionsStatus.options required")
    if data.get("Status") is not None:
        import capo_elasticsearch_service.types.option_status

        out["status"] = (
            capo_elasticsearch_service.types.option_status._deserialize_json(
                data["Status"]
            )
        )
    else:
        raise DeserializationError("DomainEndpointOptionsStatus.status required")
    return out
