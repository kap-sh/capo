"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#AdditionalLimitList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.additional_limit

AdditionalLimitList: TypeAlias = list[
    "capo_elasticsearch_service.types.additional_limit.AdditionalLimit"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AdditionalLimitList:
    import capo_elasticsearch_service.types.additional_limit

    out: AdditionalLimitList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_elasticsearch_service.types.additional_limit._deserialize_json(item)
        )
    return out
