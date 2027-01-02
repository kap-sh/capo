"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ParameterType``."""

from typing import Literal, TypeAlias, cast

"""<p>The data type of a test template parameter.</p>"""
ParameterType: TypeAlias = Literal[
    "STRING",
    "STRING_LIST",
    "INTEGER",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ParameterType:
    return cast(ParameterType, data)
