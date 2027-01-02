"""Generated from Smithy shape ``com.amazonaws.pinpoint#ListOfInAppMessageContent``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint.types.in_app_message_content

ListOfInAppMessageContent: TypeAlias = list[
    "capo_pinpoint.types.in_app_message_content.InAppMessageContent"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ListOfInAppMessageContent) -> list:
    import capo_pinpoint.types.in_app_message_content

    out: list = []
    for item in value:
        out.append(capo_pinpoint.types.in_app_message_content._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ListOfInAppMessageContent:
    import capo_pinpoint.types.in_app_message_content

    out: ListOfInAppMessageContent = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pinpoint.types.in_app_message_content._deserialize_json(item))
    return out
