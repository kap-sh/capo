"""Generated from Smithy shape ``com.amazonaws.athena#UnprocessedNamedQueryIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.unprocessed_named_query_id

UnprocessedNamedQueryIdList: TypeAlias = list[
    "capo_athena.types.unprocessed_named_query_id.UnprocessedNamedQueryId"
]


# --- restJson1 ser/de ---
def serialize_json(value: UnprocessedNamedQueryIdList) -> list:
    import capo_athena.types.unprocessed_named_query_id

    out: list = []
    for item in value:
        out.append(capo_athena.types.unprocessed_named_query_id.serialize_json(item))
    return out


def deserialize_json(data: list) -> UnprocessedNamedQueryIdList:
    import capo_athena.types.unprocessed_named_query_id

    out: UnprocessedNamedQueryIdList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_athena.types.unprocessed_named_query_id.deserialize_json(item))
    return out
