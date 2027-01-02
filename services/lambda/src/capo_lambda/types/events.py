"""Generated from Smithy shape ``com.amazonaws.lambda#Events``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_lambda.types.event

Events: TypeAlias = list["capo_lambda.types.event.Event"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Events:
    import capo_lambda.types.event

    out: Events = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lambda.types.event._deserialize_json(item))
    return out


def _redact_sensitive(value: Events) -> list[Any]:
    import capo_lambda.types.event

    return [capo_lambda.types.event._redact_sensitive(item) for item in value]
