"""Generated from Smithy shape ``com.amazonaws.datazone#MetadataGenerationRunItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.created_at
    import capo_datazone.types.created_by
    import capo_datazone.types.domain_id
    import capo_datazone.types.metadata_generation_run_identifier
    import capo_datazone.types.metadata_generation_run_status
    import capo_datazone.types.metadata_generation_run_target
    import capo_datazone.types.metadata_generation_run_type
    import capo_datazone.types.metadata_generation_run_types
    import capo_datazone.types.project_id


class MetadataGenerationRunItem(TypedDict, closed=True):
    domain_id: "capo_datazone.types.domain_id.DomainId"
    """<p>The ID of the Amazon DataZone domain in which the metadata generation run was created.</p>"""
    id: "capo_datazone.types.metadata_generation_run_identifier.MetadataGenerationRunIdentifier"
    """<p>The ID of the metadata generation run.</p>"""
    target: NotRequired[
        "capo_datazone.types.metadata_generation_run_target.MetadataGenerationRunTarget"
    ]
    """<p>The asset for which metadata was generated.</p>"""
    status: NotRequired[
        "capo_datazone.types.metadata_generation_run_status.MetadataGenerationRunStatus"
    ]
    """<p>The status of the metadata generation run.</p>"""
    type: NotRequired[
        "capo_datazone.types.metadata_generation_run_type.MetadataGenerationRunType"
    ]
    """<p>The type of the metadata generation run.</p>"""
    types: NotRequired[
        "capo_datazone.types.metadata_generation_run_types.MetadataGenerationRunTypes"
    ]
    """<p>The types of the metadata generation run.</p>"""
    created_at: NotRequired["capo_datazone.types.created_at.CreatedAt"]
    """<p>The timestamp at which the metadata generation run was created.</p>"""
    created_by: NotRequired["capo_datazone.types.created_by.CreatedBy"]
    """<p>The user who created the metadata generation run.</p>"""
    owning_project_id: "capo_datazone.types.project_id.ProjectId"
    """<p>The ID of the project that owns the asset for which the metadata generation was ran.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MetadataGenerationRunItem:
    out: MetadataGenerationRunItem = {}  # type: ignore[typeddict-item]
    if data.get("domainId") is not None:
        out["domain_id"] = data["domainId"]
    else:
        out["domain_id"] = ""
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("target") is not None:
        import capo_datazone.types.metadata_generation_run_target

        out["target"] = (
            capo_datazone.types.metadata_generation_run_target._deserialize_json(
                data["target"]
            )
        )
    if data.get("status") is not None:
        import capo_datazone.types.metadata_generation_run_status

        out["status"] = (
            capo_datazone.types.metadata_generation_run_status._deserialize_json(
                data["status"]
            )
        )
    if data.get("type") is not None:
        import capo_datazone.types.metadata_generation_run_type

        out["type"] = (
            capo_datazone.types.metadata_generation_run_type._deserialize_json(
                data["type"]
            )
        )
    if data.get("types") is not None:
        import capo_datazone.types.metadata_generation_run_types

        out["types"] = (
            capo_datazone.types.metadata_generation_run_types._deserialize_json(
                data["types"]
            )
        )
    if data.get("createdAt") is not None:
        import capo_datazone.types.created_at

        out["created_at"] = capo_datazone.types.created_at._deserialize_json(
            data["createdAt"]
        )
    if data.get("createdBy") is not None:
        out["created_by"] = data["createdBy"]
    if data.get("owningProjectId") is not None:
        out["owning_project_id"] = data["owningProjectId"]
    else:
        out["owning_project_id"] = ""
    return out
