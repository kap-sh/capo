"""Generated from Smithy shape ``com.amazonaws.connect#RelationshipCardinality``."""

from typing import Literal, TypeAlias, cast

"""<p>The cardinality of a related event source relationship, counted for each row of the primary event source. Valid values: <code>TO_ONE</code> | <code>TO_MANY</code>.</p>"""
RelationshipCardinality: TypeAlias = Literal[
    "TO_ONE",
    "TO_MANY",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RelationshipCardinality) -> str:
    return value


def _deserialize_json(data: str) -> RelationshipCardinality:
    return cast(RelationshipCardinality, data)
