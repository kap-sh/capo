"""Generated from Smithy shape ``com.amazonaws.context#ConnectionMapping``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.connection_identifier
    import capo_context.types.connection_type
    import capo_context.types.data_filter
    import capo_context.types.extraction_depth
    import capo_context.types.ontology_mapping_list
    import capo_context.types.path_segment_list


class ConnectionMapping(TypedDict, closed=True):
    connection_id: "capo_context.types.connection_identifier.ConnectionIdentifier"
    """<p>The connection, by its ID (which starts with <code>conn-</code>) or its full ARN. Required. AWS Context resolves an ID to an ARN in your account and the current Region.</p>"""
    ontology_mappings: "capo_context.types.ontology_mapping_list.OntologyMappingList"
    """<p>The ontology mappings for this connection mapping. Each entry identifies an ontology that this mapping targets. <code>BEDROCK_KNOWLEDGE_BASE</code> rejects the AWS managed Data ontology. <code>GLUE_DATA_CATALOG</code> rejects the AWS managed Enterprise and Business Process ontologies. AWS Context accepts a new or changed mapping to a customer-owned ontology only on <code>BEDROCK_KNOWLEDGE_BASE</code>. An incompatible mapping, or an ontology that isn't <code>PUBLISHED</code>, fails with <code>ValidationException</code>.</p>"""
    data_filter: NotRequired["capo_context.types.data_filter.DataFilter"]
    """<p>Optional. The data filter for this connection mapping. A document matches if it matches any filter in the list. Within a filter, all conditions must match. If you omit it, every document matches.</p>"""
    extraction_depth: NotRequired["capo_context.types.extraction_depth.ExtractionDepth"]
    """<p>Optional extraction depth override for BEDROCK_KNOWLEDGE_BASE connections.</p>"""
    path_segments: NotRequired["capo_context.types.path_segment_list.PathSegmentList"]
    """<p>The path segments that scope ingestion within the data source, 0–100 segments. Optional. An empty list is the same as omitting the field and matches everything. The segments name levels from one branch of the connection type's level hierarchy. The container levels form a contiguous prefix of that branch that starts at its root, and a link can also name the table level. AWS Context rejects a link that mixes branches. The branches are the following:</p> <ul> <li> <p> <code>GLUE_DATA_CATALOG</code> - The native branch (<code>glueDatabase, glueTable</code>) and one branch for each federated AWS data source: <code>redshiftNamespace, redshiftDatabase, redshiftSchema, redshiftTable</code>, <code>rdsInstance, rdsDatabase, rdsSchema, rdsTable</code>, <code>s3TableBucket, s3Namespace, s3Table</code>, and <code>sagemakerModelGroup</code>.</p> </li> <li> <p> <code>SNOWFLAKE</code> - <code>snowflakeDatabase, snowflakeSchema, snowflakeTable</code>.</p> </li> <li> <p> <code>DATABRICKS</code> - <code>databricksCatalog, databricksSchema, databricksTable</code>.</p> </li> </ul> <p>The connection holds the source's identity, such as the account locator or metastore ID, so it isn't a segment. AWS Context matches IDs as opaque strings against the source's coordinate values.</p>"""
    type: NotRequired["capo_context.types.connection_type.ConnectionType"]
    """<p>The connection's data source type. AWS Context sets it from the referenced connection's data source type when you create or update the mapping. Read-only.</p> <p>Valid values:</p> <ul> <li> <p> <code>GLUE_DATA_CATALOG</code> - An AWS Glue Data Catalog, or an AWS Glue connection that fronts a federated AWS data source.</p> </li> <li> <p> <code>BEDROCK_KNOWLEDGE_BASE</code> - An Amazon Bedrock knowledge base.</p> </li> <li> <p> <code>DATABRICKS</code> - A Databricks third-party catalog.</p> </li> <li> <p> <code>SNOWFLAKE</code> - A Snowflake third-party catalog.</p> </li> </ul>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ConnectionMapping) -> dict:
    out: dict = {}
    out["connectionId"] = value["connection_id"]
    import capo_context.types.ontology_mapping_list

    out["ontologyMappings"] = capo_context.types.ontology_mapping_list._serialize_cbor(
        value["ontology_mappings"]
    )
    if "data_filter" in value:
        import capo_context.types.data_filter

        out["dataFilter"] = capo_context.types.data_filter._serialize_cbor(
            value["data_filter"]
        )
    if "extraction_depth" in value:
        out["extractionDepth"] = value["extraction_depth"]
    if "path_segments" in value:
        import capo_context.types.path_segment_list

        out["pathSegments"] = capo_context.types.path_segment_list._serialize_cbor(
            value["path_segments"]
        )
    if "type" in value:
        import capo_context.types.connection_type

        out["type"] = capo_context.types.connection_type._serialize_cbor(value["type"])
    return out


def _deserialize_cbor(data: dict) -> ConnectionMapping:
    out: ConnectionMapping = {}  # type: ignore[typeddict-item]
    if data.get("connectionId") is not None:
        out["connection_id"] = data["connectionId"]
    else:
        out["connection_id"] = ""
    if data.get("ontologyMappings") is not None:
        import capo_context.types.ontology_mapping_list

        out["ontology_mappings"] = (
            capo_context.types.ontology_mapping_list._deserialize_cbor(
                data["ontologyMappings"]
            )
        )
    else:
        out["ontology_mappings"] = []
    if data.get("dataFilter") is not None:
        import capo_context.types.data_filter

        out["data_filter"] = capo_context.types.data_filter._deserialize_cbor(
            data["dataFilter"]
        )
    if data.get("extractionDepth") is not None:
        out["extraction_depth"] = data["extractionDepth"]
    if data.get("pathSegments") is not None:
        import capo_context.types.path_segment_list

        out["path_segments"] = capo_context.types.path_segment_list._deserialize_cbor(
            data["pathSegments"]
        )
    if data.get("type") is not None:
        import capo_context.types.connection_type

        out["type"] = capo_context.types.connection_type._deserialize_cbor(data["type"])
    return out
