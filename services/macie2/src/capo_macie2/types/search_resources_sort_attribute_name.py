"""Generated from Smithy shape ``com.amazonaws.macie2#SearchResourcesSortAttributeName``."""

from typing import Literal, TypeAlias

"""<p>The property to sort the query results by. Valid values are:</p>"""
SearchResourcesSortAttributeName: TypeAlias = Literal[
    "ACCOUNT_ID",
    "RESOURCE_NAME",
    "S3_CLASSIFIABLE_OBJECT_COUNT",
    "S3_CLASSIFIABLE_SIZE_IN_BYTES",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SearchResourcesSortAttributeName) -> str:
    return value
