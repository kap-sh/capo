"""Generated from Smithy shape ``com.amazonaws.qconnect#RetrieveResultList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.retrieve_result

RetrieveResultList: TypeAlias = list[
    "capo_qconnect.types.retrieve_result.RetrieveResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RetrieveResultList:
    import capo_qconnect.types.retrieve_result

    out: RetrieveResultList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qconnect.types.retrieve_result._deserialize_json(item))
    return out


def _redact_sensitive(value: RetrieveResultList) -> list[Any]:
    import capo_qconnect.types.retrieve_result

    return [
        capo_qconnect.types.retrieve_result._redact_sensitive(item) for item in value
    ]
