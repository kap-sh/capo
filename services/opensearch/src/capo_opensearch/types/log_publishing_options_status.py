"""Generated from Smithy shape ``com.amazonaws.opensearch#LogPublishingOptionsStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.log_publishing_options
    import capo_opensearch.types.option_status


class LogPublishingOptionsStatus(TypedDict, closed=True):
    options: NotRequired[
        "capo_opensearch.types.log_publishing_options.LogPublishingOptions"
    ]
    """<p>The log publishing options configured for the domain.</p>"""
    status: NotRequired["capo_opensearch.types.option_status.OptionStatus"]
    """<p>The status of the log publishing options for the domain.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LogPublishingOptionsStatus:
    out: LogPublishingOptionsStatus = {}  # type: ignore[typeddict-item]
    if data.get("Options") is not None:
        import capo_opensearch.types.log_publishing_options

        out["options"] = capo_opensearch.types.log_publishing_options._deserialize_json(
            data["Options"]
        )
    if data.get("Status") is not None:
        import capo_opensearch.types.option_status

        out["status"] = capo_opensearch.types.option_status._deserialize_json(
            data["Status"]
        )
    return out
