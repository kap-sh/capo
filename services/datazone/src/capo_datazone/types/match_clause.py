"""Generated from Smithy shape ``com.amazonaws.datazone#MatchClause``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_datazone.errors import SerializationError
from capo_datazone.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_datazone.types.entity_pattern
    import capo_datazone.types.relation_pattern


class MatchClauseRelationPatternMember(TypedDict, closed=True):
    relationPattern: "capo_datazone.types.relation_pattern.RelationPattern"


class MatchClauseEntityPatternMember(TypedDict, closed=True):
    entityPattern: "capo_datazone.types.entity_pattern.EntityPattern"


MatchClause: TypeAlias = (
    MatchClauseRelationPatternMember
    | MatchClauseEntityPatternMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: MatchClause) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"MatchClause: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "relationPattern" in value:
        import capo_datazone.types.relation_pattern

        return {
            "relationPattern": capo_datazone.types.relation_pattern._serialize_json(
                value["relationPattern"]
            )
        }
    elif "entityPattern" in value:
        import capo_datazone.types.entity_pattern

        return {
            "entityPattern": capo_datazone.types.entity_pattern._serialize_json(
                value["entityPattern"]
            )
        }
    else:
        raise SerializationError("MatchClause: no variant present")
