"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#DeleteNotificationConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.event_type


class DeleteNotificationConfigurationRequest(TypedDict, closed=True):
    event_type: "capo_iot_managed_integrations.types.event_type.EventType"
    """<p>The type of event triggering a device notification to the customer-managed destination.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteNotificationConfigurationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteNotificationConfigurationRequest:
    out: DeleteNotificationConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("EventType") is not None:
        import capo_iot_managed_integrations.types.event_type

        out["event_type"] = (
            capo_iot_managed_integrations.types.event_type.deserialize_json(
                data["EventType"]
            )
        )
    else:
        import typing

        out["event_type"] = typing.cast(
            "capo_iot_managed_integrations.types.event_type.EventType", ""
        )
    return out
