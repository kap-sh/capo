"""Generated from Smithy shape ``com.amazonaws.mgn#NetworkMigrationMapperSegmentConstruct``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_mgn.types.construct_id
    import capo_mgn.types.construct_properties
    import capo_mgn.types.enriched_properties
    import capo_mgn.types.logical_id
    import capo_mgn.types.network_migration_mapper_segment_construct_type
    import capo_mgn.types.operation_configuration_union
    import capo_mgn.types.resource_configuration
    import capo_mgn.types.segment_construct_description
    import capo_mgn.types.segment_construct_name


class NetworkMigrationMapperSegmentConstruct(TypedDict, closed=True):
    construct_id: NotRequired["capo_mgn.types.construct_id.ConstructID"]
    """<p>The unique identifier of the construct.</p>"""
    construct_type: NotRequired[
        "capo_mgn.types.network_migration_mapper_segment_construct_type.NetworkMigrationMapperSegmentConstructType"
    ]
    """<p>The type of the construct, such as VPC, subnet, security group, or route table.</p>"""
    name: NotRequired["capo_mgn.types.segment_construct_name.SegmentConstructName"]
    """<p>The name of the construct.</p>"""
    description: NotRequired[
        "capo_mgn.types.segment_construct_description.SegmentConstructDescription"
    ]
    """<p>A description of the construct.</p>"""
    logical_id: NotRequired["capo_mgn.types.logical_id.LogicalID"]
    """<p>The logical identifier for the construct in the infrastructure code.</p>"""
    excluded: NotRequired["bool"]
    """<p>Whether this construct is excluded from the migration.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the construct was created.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the construct was last updated.</p>"""
    properties: NotRequired["capo_mgn.types.construct_properties.ConstructProperties"]
    """<p>The properties and configuration of the construct.</p>"""
    enriched_properties: NotRequired[
        "capo_mgn.types.enriched_properties.EnrichedProperties"
    ]
    """<p>The construct properties using their native value types. Returned by Get, and by List when includeEnrichedProperties is true.</p>"""
    configuration: NotRequired[
        "capo_mgn.types.operation_configuration_union.OperationConfigurationUnion"
    ]
    """<p>The construct-type-specific behavioral configuration. Returned by Get, and by List when includeConfiguration is true.</p>"""
    resource_configuration: NotRequired[
        "capo_mgn.types.resource_configuration.ResourceConfiguration"
    ]
    """<p>Details of the AWS resource that the construct represents.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NetworkMigrationMapperSegmentConstruct:
    out: NetworkMigrationMapperSegmentConstruct = {}  # type: ignore[typeddict-item]
    if data.get("constructID") is not None:
        out["construct_id"] = data["constructID"]
    if data.get("constructType") is not None:
        out["construct_type"] = data["constructType"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("logicalID") is not None:
        out["logical_id"] = data["logicalID"]
    if data.get("excluded") is not None:
        out["excluded"] = data["excluded"]
    if data.get("createdAt") is not None:
        import capo_mgn.types._prelude.timestamp

        out["created_at"] = capo_mgn.types._prelude.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("updatedAt") is not None:
        import capo_mgn.types._prelude.timestamp

        out["updated_at"] = capo_mgn.types._prelude.timestamp._deserialize_json(
            data["updatedAt"]
        )
    if data.get("properties") is not None:
        import capo_mgn.types.construct_properties

        out["properties"] = capo_mgn.types.construct_properties._deserialize_json(
            data["properties"]
        )
    if data.get("enrichedProperties") is not None:
        import capo_mgn.types.enriched_properties

        out["enriched_properties"] = (
            capo_mgn.types.enriched_properties._deserialize_json(
                data["enrichedProperties"]
            )
        )
    if data.get("configuration") is not None:
        import capo_mgn.types.operation_configuration_union

        out["configuration"] = (
            capo_mgn.types.operation_configuration_union._deserialize_json(
                data["configuration"]
            )
        )
    if data.get("resourceConfiguration") is not None:
        import capo_mgn.types.resource_configuration

        out["resource_configuration"] = (
            capo_mgn.types.resource_configuration._deserialize_json(
                data["resourceConfiguration"]
            )
        )
    return out
