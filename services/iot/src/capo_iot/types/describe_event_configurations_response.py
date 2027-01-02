"""Generated from Smithy shape ``com.amazonaws.iot#DescribeEventConfigurationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.creation_date
    import capo_iot.types.event_configurations
    import capo_iot.types.last_modified_date


class DescribeEventConfigurationsResponse(TypedDict, closed=True):
    event_configurations: NotRequired[
        "capo_iot.types.event_configurations.EventConfigurations"
    ]
    """<p>The event configurations.</p>"""
    creation_date: NotRequired["capo_iot.types.creation_date.CreationDate"]
    """<p>The creation date of the event configuration.</p>"""
    last_modified_date: NotRequired[
        "capo_iot.types.last_modified_date.LastModifiedDate"
    ]
    """<p>The date the event configurations were last modified.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeEventConfigurationsResponse:
    out: DescribeEventConfigurationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("eventConfigurations") is not None:
        import capo_iot.types.event_configurations

        out["event_configurations"] = (
            capo_iot.types.event_configurations._deserialize_json(
                data["eventConfigurations"]
            )
        )
    if data.get("creationDate") is not None:
        import capo_iot.types.creation_date

        out["creation_date"] = capo_iot.types.creation_date._deserialize_json(
            data["creationDate"]
        )
    if data.get("lastModifiedDate") is not None:
        import capo_iot.types.last_modified_date

        out["last_modified_date"] = capo_iot.types.last_modified_date._deserialize_json(
            data["lastModifiedDate"]
        )
    return out
