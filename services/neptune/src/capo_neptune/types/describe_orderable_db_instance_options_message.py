"""Generated from Smithy shape ``com.amazonaws.neptune#DescribeOrderableDBInstanceOptionsMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptune.types.boolean_optional
    import capo_neptune.types.filter_list
    import capo_neptune.types.integer_optional
    import capo_neptune.types.string


class DescribeOrderableDBInstanceOptionsMessage(TypedDict, closed=True):
    engine: NotRequired["capo_neptune.types.string.String"]
    """<p>The name of the engine to retrieve DB instance options for.</p>"""
    engine_version: NotRequired["capo_neptune.types.string.String"]
    """<p>The engine version filter value. Specify this parameter to show only the available offerings matching the specified engine version.</p>"""
    db_instance_class: NotRequired["capo_neptune.types.string.String"]
    """<p>The DB instance class filter value. Specify this parameter to show only the available offerings matching the specified DB instance class.</p>"""
    license_model: NotRequired["capo_neptune.types.string.String"]
    """<p>The license model filter value. Specify this parameter to show only the available offerings matching the specified license model.</p>"""
    vpc: NotRequired["capo_neptune.types.boolean_optional.BooleanOptional"]
    """<p>The VPC filter value. Specify this parameter to show only the available VPC or non-VPC offerings.</p>"""
    filters: NotRequired["capo_neptune.types.filter_list.FilterList"]
    """<p>This parameter is not currently supported.</p>"""
    max_records: NotRequired["capo_neptune.types.integer_optional.IntegerOptional"]
    """<p> The maximum number of records to include in the response. If more records exist than the specified <code>MaxRecords</code> value, a pagination token called a marker is included in the response so that the remaining results can be retrieved.</p> <p>Default: 100</p> <p>Constraints: Minimum 20, maximum 100.</p>"""
    marker: NotRequired["capo_neptune.types.string.String"]
    """<p> An optional pagination token provided by a previous DescribeOrderableDBInstanceOptions request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by <code>MaxRecords</code> .</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeOrderableDBInstanceOptionsMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "engine" in value:
        pairs.append((f"{key_prefix}Engine", str(value["engine"])))
    if "engine_version" in value:
        pairs.append((f"{key_prefix}EngineVersion", str(value["engine_version"])))
    if "db_instance_class" in value:
        pairs.append((f"{key_prefix}DBInstanceClass", str(value["db_instance_class"])))
    if "license_model" in value:
        pairs.append((f"{key_prefix}LicenseModel", str(value["license_model"])))
    if "vpc" in value:
        pairs.append((f"{key_prefix}Vpc", "true" if value["vpc"] else "false"))
    if "filters" in value:
        import capo_neptune.types.filter_list

        capo_neptune.types.filter_list._serialize_query(
            value["filters"], pairs, f"{key_prefix}Filters"
        )
    if "max_records" in value:
        pairs.append((f"{key_prefix}MaxRecords", str(value["max_records"])))
    if "marker" in value:
        pairs.append((f"{key_prefix}Marker", str(value["marker"])))
