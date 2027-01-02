"""Generated from Smithy shape ``com.amazonaws.neptune#CreateDBClusterParameterGroupResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.db_cluster_parameter_group


class CreateDBClusterParameterGroupResult(TypedDict, closed=True):
    db_cluster_parameter_group: NotRequired[
        "capo_neptune.types.db_cluster_parameter_group.DBClusterParameterGroup"
    ]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CreateDBClusterParameterGroupResult:
    out: CreateDBClusterParameterGroupResult = {}  # type: ignore[typeddict-item]
    child_db_cluster_parameter_group = el.find("DBClusterParameterGroup")
    if child_db_cluster_parameter_group is not None:
        import capo_neptune.types.db_cluster_parameter_group

        out["db_cluster_parameter_group"] = (
            capo_neptune.types.db_cluster_parameter_group._deserialize_query(
                child_db_cluster_parameter_group
            )
        )
    return out
