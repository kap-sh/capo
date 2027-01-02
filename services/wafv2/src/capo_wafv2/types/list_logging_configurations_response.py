"""Generated from Smithy shape ``com.amazonaws.wafv2#ListLoggingConfigurationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.logging_configurations
    import capo_wafv2.types.next_marker


class ListLoggingConfigurationsResponse(TypedDict, closed=True):
    logging_configurations: NotRequired[
        "capo_wafv2.types.logging_configurations.LoggingConfigurations"
    ]
    """<p>Array of logging configurations. If you specified a <code>Limit</code> in your request, this might not be the full list. </p>"""
    next_marker: NotRequired["capo_wafv2.types.next_marker.NextMarker"]
    """<p>When you request a list of objects with a <code>Limit</code> setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a <code>NextMarker</code> value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListLoggingConfigurationsResponse:
    out: ListLoggingConfigurationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("LoggingConfigurations") is not None:
        import capo_wafv2.types.logging_configurations

        out["logging_configurations"] = (
            capo_wafv2.types.logging_configurations._deserialize_aws_json_1_1(
                data["LoggingConfigurations"]
            )
        )
    if data.get("NextMarker") is not None:
        out["next_marker"] = data["NextMarker"]
    return out
