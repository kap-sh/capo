"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#LogPublishingOptionsStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.log_publishing_options
    import capo_elasticsearch_service.types.option_status


class LogPublishingOptionsStatus(TypedDict, closed=True):
    options: NotRequired[
        "capo_elasticsearch_service.types.log_publishing_options.LogPublishingOptions"
    ]
    """<p>The log publishing options configured for the Elasticsearch domain.</p>"""
    status: NotRequired["capo_elasticsearch_service.types.option_status.OptionStatus"]
    """<p>The status of the log publishing options for the Elasticsearch domain. See <code>OptionStatus</code> for the status information that's included. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LogPublishingOptionsStatus:
    out: LogPublishingOptionsStatus = {}  # type: ignore[typeddict-item]
    if data.get("Options") is not None:
        import capo_elasticsearch_service.types.log_publishing_options

        out["options"] = (
            capo_elasticsearch_service.types.log_publishing_options._deserialize_json(
                data["Options"]
            )
        )
    if data.get("Status") is not None:
        import capo_elasticsearch_service.types.option_status

        out["status"] = (
            capo_elasticsearch_service.types.option_status._deserialize_json(
                data["Status"]
            )
        )
    return out
