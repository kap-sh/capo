"""Generated from Smithy shape ``com.amazonaws.iotevents#DescribeLoggingOptionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events.types.logging_options


class DescribeLoggingOptionsResponse(TypedDict, closed=True):
    logging_options: NotRequired["capo_iot_events.types.logging_options.LoggingOptions"]
    """<p>The current settings of the AWS IoT Events logging options.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeLoggingOptionsResponse:
    out: DescribeLoggingOptionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("loggingOptions") is not None:
        import capo_iot_events.types.logging_options

        out["logging_options"] = (
            capo_iot_events.types.logging_options._deserialize_json(
                data["loggingOptions"]
            )
        )
    return out
