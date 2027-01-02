"""Generated from Smithy shape ``com.amazonaws.elasticache#ResetCacheParameterGroupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticache.types.boolean
    import capo_elasticache.types.parameter_name_value_list
    import capo_elasticache.types.string


class ResetCacheParameterGroupMessage(TypedDict, closed=True):
    cache_parameter_group_name: NotRequired["capo_elasticache.types.string.String"]
    """<p>The name of the cache parameter group to reset.</p>"""
    reset_all_parameters: NotRequired["capo_elasticache.types.boolean.Boolean"]
    """<p>If <code>true</code>, all parameters in the cache parameter group are reset to their default values. If <code>false</code>, only the parameters listed by <code>ParameterNameValues</code> are reset to their default values.</p> <p>Valid values: <code>true</code> | <code>false</code> </p>"""
    parameter_name_values: NotRequired[
        "capo_elasticache.types.parameter_name_value_list.ParameterNameValueList"
    ]
    """<p>An array of parameter names to reset to their default values. If <code>ResetAllParameters</code> is <code>true</code>, do not use <code>ParameterNameValues</code>. If <code>ResetAllParameters</code> is <code>false</code>, you must specify the name of at least one parameter to reset.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ResetCacheParameterGroupMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "cache_parameter_group_name" in value:
        pairs.append(
            (
                f"{key_prefix}CacheParameterGroupName",
                str(value["cache_parameter_group_name"]),
            )
        )
    if "reset_all_parameters" in value:
        pairs.append(
            (
                f"{key_prefix}ResetAllParameters",
                "true" if value["reset_all_parameters"] else "false",
            )
        )
    if "parameter_name_values" in value:
        import capo_elasticache.types.parameter_name_value_list

        capo_elasticache.types.parameter_name_value_list._serialize_query(
            value["parameter_name_values"], pairs, f"{key_prefix}ParameterNameValues"
        )
