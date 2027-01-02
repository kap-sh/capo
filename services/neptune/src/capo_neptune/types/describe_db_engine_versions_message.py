"""Generated from Smithy shape ``com.amazonaws.neptune#DescribeDBEngineVersionsMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptune.types.boolean
    import capo_neptune.types.boolean_optional
    import capo_neptune.types.filter_list
    import capo_neptune.types.integer_optional
    import capo_neptune.types.string


class DescribeDBEngineVersionsMessage(TypedDict, closed=True):
    engine: NotRequired["capo_neptune.types.string.String"]
    """<p>The database engine to return.</p>"""
    engine_version: NotRequired["capo_neptune.types.string.String"]
    """<p>The database engine version to return.</p> <p>Example: <code>5.1.49</code> </p>"""
    db_parameter_group_family: NotRequired["capo_neptune.types.string.String"]
    """<p>The name of a specific DB parameter group family to return details for.</p> <p>Constraints:</p> <ul> <li> <p>If supplied, must match an existing DBParameterGroupFamily.</p> </li> </ul>"""
    filters: NotRequired["capo_neptune.types.filter_list.FilterList"]
    """<p>Not currently supported.</p>"""
    max_records: NotRequired["capo_neptune.types.integer_optional.IntegerOptional"]
    """<p> The maximum number of records to include in the response. If more than the <code>MaxRecords</code> value is available, a pagination token called a marker is included in the response so that the following results can be retrieved.</p> <p>Default: 100</p> <p>Constraints: Minimum 20, maximum 100.</p>"""
    marker: NotRequired["capo_neptune.types.string.String"]
    """<p> An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by <code>MaxRecords</code>.</p>"""
    default_only: NotRequired["capo_neptune.types.boolean.Boolean"]
    """<p>Indicates that only the default version of the specified engine or engine and major version combination is returned.</p>"""
    list_supported_character_sets: NotRequired[
        "capo_neptune.types.boolean_optional.BooleanOptional"
    ]
    """<p>If this parameter is specified and the requested engine supports the <code>CharacterSetName</code> parameter for <code>CreateDBInstance</code>, the response includes a list of supported character sets for each engine version.</p>"""
    list_supported_timezones: NotRequired[
        "capo_neptune.types.boolean_optional.BooleanOptional"
    ]
    """<p>If this parameter is specified and the requested engine supports the <code>TimeZone</code> parameter for <code>CreateDBInstance</code>, the response includes a list of supported time zones for each engine version.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeDBEngineVersionsMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "engine" in value:
        pairs.append((f"{key_prefix}Engine", str(value["engine"])))
    if "engine_version" in value:
        pairs.append((f"{key_prefix}EngineVersion", str(value["engine_version"])))
    if "db_parameter_group_family" in value:
        pairs.append(
            (
                f"{key_prefix}DBParameterGroupFamily",
                str(value["db_parameter_group_family"]),
            )
        )
    if "filters" in value:
        import capo_neptune.types.filter_list

        capo_neptune.types.filter_list._serialize_query(
            value["filters"], pairs, f"{key_prefix}Filters"
        )
    if "max_records" in value:
        pairs.append((f"{key_prefix}MaxRecords", str(value["max_records"])))
    if "marker" in value:
        pairs.append((f"{key_prefix}Marker", str(value["marker"])))
    if "default_only" in value:
        pairs.append(
            (f"{key_prefix}DefaultOnly", "true" if value["default_only"] else "false")
        )
    if "list_supported_character_sets" in value:
        pairs.append(
            (
                f"{key_prefix}ListSupportedCharacterSets",
                "true" if value["list_supported_character_sets"] else "false",
            )
        )
    if "list_supported_timezones" in value:
        pairs.append(
            (
                f"{key_prefix}ListSupportedTimezones",
                "true" if value["list_supported_timezones"] else "false",
            )
        )
