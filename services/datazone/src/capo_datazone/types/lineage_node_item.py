"""Generated from Smithy shape ``com.amazonaws.datazone#LineageNodeItem``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_datazone.types.created_at
    import capo_datazone.types.created_by
    import capo_datazone.types.domain_id
    import capo_datazone.types.form_output_list
    import capo_datazone.types.lineage_node_id
    import capo_datazone.types.lineage_node_ids
    import capo_datazone.types.revision
    import capo_datazone.types.updated_at
    import capo_datazone.types.updated_by


class LineageNodeItem(TypedDict, closed=True):
    domain_id: "capo_datazone.types.domain_id.DomainId"
    """<p>The ID of the domain of the data lineage node.</p>"""
    name: NotRequired["str"]
    """<p>The name of the data lineage node.</p>"""
    description: NotRequired["str"]
    """<p>The description of the data lineage node.</p>"""
    created_at: NotRequired["capo_datazone.types.created_at.CreatedAt"]
    """<p>The timestamp at which the data lineage node was created.</p>"""
    created_by: NotRequired["capo_datazone.types.created_by.CreatedBy"]
    """<p>The user who created the data lineage node.</p>"""
    updated_at: NotRequired["capo_datazone.types.updated_at.UpdatedAt"]
    """<p>The timestamp at which the data lineage node was updated.</p>"""
    updated_by: NotRequired["capo_datazone.types.updated_by.UpdatedBy"]
    """<p>The user who updated the data lineage node.</p>"""
    id: "capo_datazone.types.lineage_node_id.LineageNodeId"
    """<p>The ID of the data lineage node.</p>"""
    type_name: "str"
    """<p>The name of the type of the data lineage node.</p>"""
    type_revision: NotRequired["capo_datazone.types.revision.Revision"]
    """<p>The type of the revision of the data lineage node.</p>"""
    source_identifier: NotRequired["str"]
    """<p>The alternate ID of the data lineage node.</p>"""
    event_timestamp: NotRequired["datetime.datetime"]
    """<p>The event timestamp of the data lineage node.</p>"""
    forms_output: NotRequired["capo_datazone.types.form_output_list.FormOutputList"]
    """<p>The forms included in the additional attributes of a data lineage node.</p>"""
    upstream_lineage_node_ids: NotRequired[
        "capo_datazone.types.lineage_node_ids.LineageNodeIds"
    ]
    """<p>The IDs of the upstream data lineage nodes.</p>"""
    downstream_lineage_node_ids: NotRequired[
        "capo_datazone.types.lineage_node_ids.LineageNodeIds"
    ]
    """<p>The IDs of the downstream data lineage nodes.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LineageNodeItem:
    out: LineageNodeItem = {}  # type: ignore[typeddict-item]
    if data.get("domainId") is not None:
        out["domain_id"] = data["domainId"]
    else:
        out["domain_id"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("createdAt") is not None:
        import capo_datazone.types.created_at

        out["created_at"] = capo_datazone.types.created_at._deserialize_json(
            data["createdAt"]
        )
    if data.get("createdBy") is not None:
        out["created_by"] = data["createdBy"]
    if data.get("updatedAt") is not None:
        import capo_datazone.types.updated_at

        out["updated_at"] = capo_datazone.types.updated_at._deserialize_json(
            data["updatedAt"]
        )
    if data.get("updatedBy") is not None:
        out["updated_by"] = data["updatedBy"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("typeName") is not None:
        out["type_name"] = data["typeName"]
    else:
        out["type_name"] = ""
    if data.get("typeRevision") is not None:
        out["type_revision"] = data["typeRevision"]
    if data.get("sourceIdentifier") is not None:
        out["source_identifier"] = data["sourceIdentifier"]
    if data.get("eventTimestamp") is not None:
        import capo_datazone.types._prelude.timestamp

        out["event_timestamp"] = (
            capo_datazone.types._prelude.timestamp._deserialize_json(
                data["eventTimestamp"]
            )
        )
    if data.get("formsOutput") is not None:
        import capo_datazone.types.form_output_list

        out["forms_output"] = capo_datazone.types.form_output_list._deserialize_json(
            data["formsOutput"]
        )
    if data.get("upstreamLineageNodeIds") is not None:
        import capo_datazone.types.lineage_node_ids

        out["upstream_lineage_node_ids"] = (
            capo_datazone.types.lineage_node_ids._deserialize_json(
                data["upstreamLineageNodeIds"]
            )
        )
    if data.get("downstreamLineageNodeIds") is not None:
        import capo_datazone.types.lineage_node_ids

        out["downstream_lineage_node_ids"] = (
            capo_datazone.types.lineage_node_ids._deserialize_json(
                data["downstreamLineageNodeIds"]
            )
        )
    return out


def _redact_sensitive(value: LineageNodeItem) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "forms_output" in value:
        import capo_datazone.types.form_output_list

        out["forms_output"] = capo_datazone.types.form_output_list._redact_sensitive(
            value["forms_output"]
        )
    return out
