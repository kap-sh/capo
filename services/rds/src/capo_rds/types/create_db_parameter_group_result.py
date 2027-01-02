"""Generated from Smithy shape ``com.amazonaws.rds#CreateDBParameterGroupResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_parameter_group


class CreateDBParameterGroupResult(TypedDict, closed=True):
    db_parameter_group: NotRequired[
        "capo_rds.types.db_parameter_group.DBParameterGroup"
    ]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CreateDBParameterGroupResult:
    out: CreateDBParameterGroupResult = {}  # type: ignore[typeddict-item]
    child_db_parameter_group = el.find("DBParameterGroup")
    if child_db_parameter_group is not None:
        import capo_rds.types.db_parameter_group

        out["db_parameter_group"] = (
            capo_rds.types.db_parameter_group._deserialize_query(
                child_db_parameter_group
            )
        )
    return out
