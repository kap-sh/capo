"""Generated from Smithy shape ``com.amazonaws.rtbfabric#ModulePermission``."""

from typing import Literal, TypeAlias, cast

"""<p>A data-access grant that a version holds.</p>"""
ModulePermission: TypeAlias = Literal[
    "READ_REQUEST_BODY",
    "READ_REQUEST_HEADERS",
    "MUTATE_REQUEST_BODY",
    "ENRICH_REQUEST_HEADERS",
    "ENRICH_REQUEST_EXT",
    "FILTER",
]


# --- restJson1 ser/de ---
def serialize_json(value: ModulePermission) -> str:
    return value


def deserialize_json(data: str) -> ModulePermission:
    return cast(ModulePermission, data)
