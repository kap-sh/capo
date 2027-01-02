"""Generated from Smithy shape ``com.amazonaws.chimesdkmeetings#BatchCreateAttendeeErrorList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_meetings.types.create_attendee_error

BatchCreateAttendeeErrorList: TypeAlias = list[
    "capo_chime_sdk_meetings.types.create_attendee_error.CreateAttendeeError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchCreateAttendeeErrorList:
    import capo_chime_sdk_meetings.types.create_attendee_error

    out: BatchCreateAttendeeErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_chime_sdk_meetings.types.create_attendee_error._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: BatchCreateAttendeeErrorList) -> list[Any]:
    import capo_chime_sdk_meetings.types.create_attendee_error

    return [
        capo_chime_sdk_meetings.types.create_attendee_error._redact_sensitive(item)
        for item in value
    ]
