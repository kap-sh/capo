"""Generated from Smithy shape ``com.amazonaws.chime#PutEventsConfigurationResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime.types.events_configuration


class PutEventsConfigurationResponse(TypedDict, closed=True):
    events_configuration: NotRequired[
        "capo_chime.types.events_configuration.EventsConfiguration"
    ]
    """<p>The configuration that allows a bot to receive outgoing events. Can be an HTTPS endpoint or an AWS Lambda function ARN.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutEventsConfigurationResponse:
    out: PutEventsConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("EventsConfiguration") is not None:
        import capo_chime.types.events_configuration

        out["events_configuration"] = (
            capo_chime.types.events_configuration._deserialize_json(
                data["EventsConfiguration"]
            )
        )
    return out


def _redact_sensitive(value: PutEventsConfigurationResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "events_configuration" in value:
        import capo_chime.types.events_configuration

        out["events_configuration"] = (
            capo_chime.types.events_configuration._redact_sensitive(
                value["events_configuration"]
            )
        )
    return out
