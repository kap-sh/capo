"""Generated from Smithy shape ``com.amazonaws.securityhub#KeywordFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.keyword_filter

KeywordFilterList: TypeAlias = list[
    "capo_securityhub.types.keyword_filter.KeywordFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: KeywordFilterList) -> list:
    import capo_securityhub.types.keyword_filter

    out: list = []
    for item in value:
        out.append(capo_securityhub.types.keyword_filter._serialize_json(item))
    return out


def _deserialize_json(data: list) -> KeywordFilterList:
    import capo_securityhub.types.keyword_filter

    out: KeywordFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.keyword_filter._deserialize_json(item))
    return out
