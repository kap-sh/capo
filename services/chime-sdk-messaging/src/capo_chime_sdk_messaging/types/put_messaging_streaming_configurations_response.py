"""Generated from Smithy shape ``com.amazonaws.chimesdkmessaging#PutMessagingStreamingConfigurationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_messaging.types.streaming_configuration_list


class PutMessagingStreamingConfigurationsResponse(TypedDict, closed=True):
    streaming_configurations: NotRequired[
        "capo_chime_sdk_messaging.types.streaming_configuration_list.StreamingConfigurationList"
    ]
    """<p>The requested streaming configurations.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutMessagingStreamingConfigurationsResponse:
    out: PutMessagingStreamingConfigurationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("StreamingConfigurations") is not None:
        import capo_chime_sdk_messaging.types.streaming_configuration_list

        out["streaming_configurations"] = (
            capo_chime_sdk_messaging.types.streaming_configuration_list._deserialize_json(
                data["StreamingConfigurations"]
            )
        )
    return out
