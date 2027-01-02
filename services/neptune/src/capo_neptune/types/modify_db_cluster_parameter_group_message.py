"""Generated from Smithy shape ``com.amazonaws.neptune#ModifyDBClusterParameterGroupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptune.types.parameters_list
    import capo_neptune.types.string


class ModifyDBClusterParameterGroupMessage(TypedDict, closed=True):
    db_cluster_parameter_group_name: NotRequired["capo_neptune.types.string.String"]
    """<p>The name of the DB cluster parameter group to modify.</p>"""
    parameters: NotRequired["capo_neptune.types.parameters_list.ParametersList"]
    """<p>A list of parameters in the DB cluster parameter group to modify.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ModifyDBClusterParameterGroupMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "db_cluster_parameter_group_name" in value:
        pairs.append(
            (
                f"{key_prefix}DBClusterParameterGroupName",
                str(value["db_cluster_parameter_group_name"]),
            )
        )
    if "parameters" in value:
        import capo_neptune.types.parameters_list

        capo_neptune.types.parameters_list._serialize_query(
            value["parameters"], pairs, f"{key_prefix}Parameters"
        )
