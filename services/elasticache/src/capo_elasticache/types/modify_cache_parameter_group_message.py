"""Generated from Smithy shape ``com.amazonaws.elasticache#ModifyCacheParameterGroupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticache.types.parameter_name_value_list
    import capo_elasticache.types.string


class ModifyCacheParameterGroupMessage(TypedDict, closed=True):
    cache_parameter_group_name: NotRequired["capo_elasticache.types.string.String"]
    """<p>The name of the cache parameter group to modify.</p>"""
    parameter_name_values: NotRequired[
        "capo_elasticache.types.parameter_name_value_list.ParameterNameValueList"
    ]
    """<p>An array of parameter names and values for the parameter update. You must supply at least one parameter name and value; subsequent arguments are optional. A maximum of 20 parameters may be modified per request.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ModifyCacheParameterGroupMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "cache_parameter_group_name" in value:
        pairs.append(
            (
                f"{key_prefix}CacheParameterGroupName",
                str(value["cache_parameter_group_name"]),
            )
        )
    if "parameter_name_values" in value:
        import capo_elasticache.types.parameter_name_value_list

        capo_elasticache.types.parameter_name_value_list._serialize_query(
            value["parameter_name_values"], pairs, f"{key_prefix}ParameterNameValues"
        )
