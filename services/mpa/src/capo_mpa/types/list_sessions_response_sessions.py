"""Generated from Smithy shape ``com.amazonaws.mpa#ListSessionsResponseSessions``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_mpa.types.list_sessions_response_session

ListSessionsResponseSessions: TypeAlias = list[
    "capo_mpa.types.list_sessions_response_session.ListSessionsResponseSession"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListSessionsResponseSessions:
    import capo_mpa.types.list_sessions_response_session

    out: ListSessionsResponseSessions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mpa.types.list_sessions_response_session._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: ListSessionsResponseSessions) -> list[Any]:
    import capo_mpa.types.list_sessions_response_session

    return [
        capo_mpa.types.list_sessions_response_session._redact_sensitive(item)
        for item in value
    ]
