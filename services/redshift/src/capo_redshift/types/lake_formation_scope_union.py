"""Generated from Smithy shape ``com.amazonaws.redshift#LakeFormationScopeUnion``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_redshift._protocol.xml import Element
from capo_redshift.errors import DeserializationError, SerializationError
from capo_redshift.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_redshift.types.lake_formation_query


class LakeFormationScopeUnionLakeFormationQueryMember(TypedDict, closed=True):
    LakeFormationQuery: "capo_redshift.types.lake_formation_query.LakeFormationQuery"


LakeFormationScopeUnion: TypeAlias = (
    LakeFormationScopeUnionLakeFormationQueryMember | UnknownUnionMember
)


# --- awsQuery ser/de ---
def _serialize_query(
    value: LakeFormationScopeUnion, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if "$unknown" in value:
        raise SerializationError(
            f"LakeFormationScopeUnion: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "LakeFormationQuery" in value:
        import capo_redshift.types.lake_formation_query

        capo_redshift.types.lake_formation_query._serialize_query(
            value["LakeFormationQuery"], pairs, f"{prefix}.LakeFormationQuery"
        )
    else:
        raise SerializationError("LakeFormationScopeUnion: no variant present")


def _deserialize_query(el: Element) -> LakeFormationScopeUnion:
    for child in el:
        if child.tag == "LakeFormationQuery":
            import capo_redshift.types.lake_formation_query

            return {
                "LakeFormationQuery": capo_redshift.types.lake_formation_query._deserialize_query(
                    child
                )
            }
        else:
            return {"$unknown": {"name": child.tag}}
    raise DeserializationError("LakeFormationScopeUnion: no recognized variant element")
