"""Generated from Smithy shape ``com.amazonaws.datazone#LineageNodeTypeItem``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.created_at
    import capo_datazone.types.created_by
    import capo_datazone.types.domain_id
    import capo_datazone.types.forms_output_map
    import capo_datazone.types.revision
    import capo_datazone.types.updated_at
    import capo_datazone.types.updated_by


class LineageNodeTypeItem(TypedDict, closed=True):
    domain_id: "capo_datazone.types.domain_id.DomainId"
    """<p>The ID of the domain where the data lineage node type lives.</p>"""
    name: NotRequired["str"]
    """<p>The name of the data lineage node type.</p>"""
    description: NotRequired["str"]
    """<p>The description of the data lineage node type.</p>"""
    created_at: NotRequired["capo_datazone.types.created_at.CreatedAt"]
    """<p>The timestamp at which the data lineage node type was created.</p>"""
    created_by: NotRequired["capo_datazone.types.created_by.CreatedBy"]
    """<p>The user who created the data lineage node type.</p>"""
    updated_at: NotRequired["capo_datazone.types.updated_at.UpdatedAt"]
    """<p>The timestamp at which the data lineage node type was updated.</p>"""
    updated_by: NotRequired["capo_datazone.types.updated_by.UpdatedBy"]
    """<p>The user who updated the data lineage node type.</p>"""
    revision: "capo_datazone.types.revision.Revision"
    """<p>The revision of the data lineage node type.</p>"""
    forms_output: "capo_datazone.types.forms_output_map.FormsOutputMap"
    """<p>The forms output of the data lineage node type.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LineageNodeTypeItem:
    out: LineageNodeTypeItem = {}  # type: ignore[typeddict-item]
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
    if data.get("revision") is not None:
        out["revision"] = data["revision"]
    else:
        out["revision"] = ""
    if data.get("formsOutput") is not None:
        import capo_datazone.types.forms_output_map

        out["forms_output"] = capo_datazone.types.forms_output_map._deserialize_json(
            data["formsOutput"]
        )
    else:
        out["forms_output"] = {}
    return out


def _redact_sensitive(value: LineageNodeTypeItem) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "forms_output" in value:
        import capo_datazone.types.forms_output_map

        out["forms_output"] = capo_datazone.types.forms_output_map._redact_sensitive(
            value["forms_output"]
        )
    return out
