"""Generated from Smithy shape ``com.amazonaws.lakeformation#DatabaseLFTagsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lakeformation.types.tagged_database

DatabaseLFTagsList: TypeAlias = list[
    "capo_lakeformation.types.tagged_database.TaggedDatabase"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> DatabaseLFTagsList:
    import capo_lakeformation.types.tagged_database

    out: DatabaseLFTagsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lakeformation.types.tagged_database.deserialize_json(item))
    return out
