"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#BatchGetErrorCode``."""

from typing import Literal, TypeAlias, cast

"""<p>The category of a failure for one ID in a batch operation.</p> <dl> <dt>RESOURCE_NOT_FOUND</dt> <dd> <p>The requested resource was not found. Don't retry the request for this ID.</p> </dd> <dt>INTERNAL_SERVICE_ERROR</dt> <dd> <p>An internal error occurred for this ID while the rest of the request succeeded. You can retry the request for this ID.</p> </dd> </dl>"""
BatchGetErrorCode: TypeAlias = Literal[
    "RESOURCE_NOT_FOUND",
    "INTERNAL_SERVICE_ERROR",
]


# --- restJson1 ser/de ---
def serialize_json(value: BatchGetErrorCode) -> str:
    return value


def deserialize_json(data: str) -> BatchGetErrorCode:
    return cast(BatchGetErrorCode, data)
