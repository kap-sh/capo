"""Generated from Smithy shape ``com.amazonaws.opensearch#DirectQueryOpenSearchARNList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.arn

DirectQueryOpenSearchARNList: TypeAlias = list["capo_opensearch.types.arn.ARN"]


# --- restJson1 ser/de ---
def _serialize_json(value: DirectQueryOpenSearchARNList) -> list:
    return list(value)


def _deserialize_json(data: list) -> DirectQueryOpenSearchARNList:
    return [item for item in data if item is not None]
