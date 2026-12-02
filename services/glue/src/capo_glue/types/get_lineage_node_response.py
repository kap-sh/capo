"""Generated from Smithy shape ``com.amazonaws.glue#GetLineageNodeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.lineage_event_timestamp
    import capo_glue.types.lineage_form_list
    import capo_glue.types.lineage_node_id
    import capo_glue.types.lineage_node_name
    import capo_glue.types.lineage_node_reference_list
    import capo_glue.types.lineage_node_source_identifier
    import capo_glue.types.lineage_node_type_name
    import capo_glue.types.metadata_description


class GetLineageNodeResponse(TypedDict, closed=True):
    id: "capo_glue.types.lineage_node_id.LineageNodeId"
    """<p>The ID of the lineage node.</p>"""
    type_name: "capo_glue.types.lineage_node_type_name.LineageNodeTypeName"
    """<p>The name of the type of the specified lineage node.</p>"""
    source_identifier: NotRequired[
        "capo_glue.types.lineage_node_source_identifier.LineageNodeSourceIdentifier"
    ]
    """<p>The source identifier of the lineage node, such as the ARN of a Data Catalog table.</p>"""
    event_timestamp: NotRequired[
        "capo_glue.types.lineage_event_timestamp.LineageEventTimestamp"
    ]
    """<p>The timestamp of the event described in the lineage node.</p>"""
    name: NotRequired["capo_glue.types.lineage_node_name.LineageNodeName"]
    """<p>The name of the lineage node.</p>"""
    description: NotRequired["capo_glue.types.metadata_description.MetadataDescription"]
    """<p>The description of the lineage node.</p>"""
    upstream_nodes: NotRequired[
        "capo_glue.types.lineage_node_reference_list.LineageNodeReferenceList"
    ]
    """<p>The upstream nodes of the specified lineage node.</p>"""
    downstream_nodes: NotRequired[
        "capo_glue.types.lineage_node_reference_list.LineageNodeReferenceList"
    ]
    """<p>The downstream nodes of the specified lineage node.</p>"""
    forms_output: NotRequired["capo_glue.types.lineage_form_list.LineageFormList"]
    """<p>The metadata of the specified lineage node, as a list of forms.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GetLineageNodeResponse) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    out["TypeName"] = value["type_name"]
    if "source_identifier" in value:
        out["SourceIdentifier"] = value["source_identifier"]
    if "event_timestamp" in value:
        import capo_glue.types.lineage_event_timestamp

        out["EventTimestamp"] = (
            capo_glue.types.lineage_event_timestamp.serialize_aws_json_1_1(
                value["event_timestamp"]
            )
        )
    if "name" in value:
        out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    if "upstream_nodes" in value:
        import capo_glue.types.lineage_node_reference_list

        out["UpstreamNodes"] = (
            capo_glue.types.lineage_node_reference_list.serialize_aws_json_1_1(
                value["upstream_nodes"]
            )
        )
    if "downstream_nodes" in value:
        import capo_glue.types.lineage_node_reference_list

        out["DownstreamNodes"] = (
            capo_glue.types.lineage_node_reference_list.serialize_aws_json_1_1(
                value["downstream_nodes"]
            )
        )
    if "forms_output" in value:
        import capo_glue.types.lineage_form_list

        out["FormsOutput"] = capo_glue.types.lineage_form_list.serialize_aws_json_1_1(
            value["forms_output"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> GetLineageNodeResponse:
    out: GetLineageNodeResponse = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    if data.get("TypeName") is not None:
        out["type_name"] = data["TypeName"]
    else:
        out["type_name"] = ""
    if data.get("SourceIdentifier") is not None:
        out["source_identifier"] = data["SourceIdentifier"]
    if data.get("EventTimestamp") is not None:
        import capo_glue.types.lineage_event_timestamp

        out["event_timestamp"] = (
            capo_glue.types.lineage_event_timestamp.deserialize_aws_json_1_1(
                data["EventTimestamp"]
            )
        )
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("UpstreamNodes") is not None:
        import capo_glue.types.lineage_node_reference_list

        out["upstream_nodes"] = (
            capo_glue.types.lineage_node_reference_list.deserialize_aws_json_1_1(
                data["UpstreamNodes"]
            )
        )
    if data.get("DownstreamNodes") is not None:
        import capo_glue.types.lineage_node_reference_list

        out["downstream_nodes"] = (
            capo_glue.types.lineage_node_reference_list.deserialize_aws_json_1_1(
                data["DownstreamNodes"]
            )
        )
    if data.get("FormsOutput") is not None:
        import capo_glue.types.lineage_form_list

        out["forms_output"] = (
            capo_glue.types.lineage_form_list.deserialize_aws_json_1_1(
                data["FormsOutput"]
            )
        )
    return out
