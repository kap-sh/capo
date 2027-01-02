"""Generated from Smithy shape ``com.amazonaws.datazone#StartMetadataGenerationRunInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.client_token
    import capo_datazone.types.domain_id
    import capo_datazone.types.metadata_generation_run_target
    import capo_datazone.types.metadata_generation_run_type
    import capo_datazone.types.metadata_generation_run_types
    import capo_datazone.types.project_id


class StartMetadataGenerationRunInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The ID of the Amazon DataZone domain where you want to start a metadata generation run.</p>"""
    type: NotRequired[
        "capo_datazone.types.metadata_generation_run_type.MetadataGenerationRunType"
    ]
    """<p>The type of the metadata generation run.</p>"""
    types: NotRequired[
        "capo_datazone.types.metadata_generation_run_types.MetadataGenerationRunTypes"
    ]
    """<p>The types of the metadata generation run.</p>"""
    target: (
        "capo_datazone.types.metadata_generation_run_target.MetadataGenerationRunTarget"
    )
    """<p>The asset for which you want to start a metadata generation run.</p>"""
    client_token: NotRequired["capo_datazone.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier to ensure idempotency of the request. This field is automatically populated if not provided.</p>"""
    owning_project_identifier: "capo_datazone.types.project_id.ProjectId"
    """<p>The ID of the project that owns the asset for which you want to start a metadata generation run.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartMetadataGenerationRunInput) -> dict:
    out: dict = {}
    if "type" in value:
        import capo_datazone.types.metadata_generation_run_type

        out["type"] = capo_datazone.types.metadata_generation_run_type._serialize_json(
            value["type"]
        )
    if "types" in value:
        import capo_datazone.types.metadata_generation_run_types

        out["types"] = (
            capo_datazone.types.metadata_generation_run_types._serialize_json(
                value["types"]
            )
        )
    import capo_datazone.types.metadata_generation_run_target

    out["target"] = capo_datazone.types.metadata_generation_run_target._serialize_json(
        value["target"]
    )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    out["owningProjectIdentifier"] = value["owning_project_identifier"]
    return out
