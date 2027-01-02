"""Generated from Smithy shape ``com.amazonaws.qconnect#RetrievalFilterList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.retrieval_filter_configuration

RetrievalFilterList: TypeAlias = list[
    "capo_qconnect.types.retrieval_filter_configuration.RetrievalFilterConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RetrievalFilterList) -> list:
    import capo_qconnect.types.retrieval_filter_configuration

    out: list = []
    for item in value:
        out.append(
            capo_qconnect.types.retrieval_filter_configuration._serialize_json(item)
        )
    return out


def _redact_sensitive(value: RetrievalFilterList) -> list[Any]:
    import capo_qconnect.types.retrieval_filter_configuration

    return [
        capo_qconnect.types.retrieval_filter_configuration._redact_sensitive(item)
        for item in value
    ]
