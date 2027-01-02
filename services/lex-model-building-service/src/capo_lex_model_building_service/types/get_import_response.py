"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#GetImportResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.import_status
    import capo_lex_model_building_service.types.merge_strategy
    import capo_lex_model_building_service.types.name
    import capo_lex_model_building_service.types.resource_type
    import capo_lex_model_building_service.types.string
    import capo_lex_model_building_service.types.string_list
    import capo_lex_model_building_service.types.timestamp


class GetImportResponse(TypedDict, closed=True):
    name: NotRequired["capo_lex_model_building_service.types.name.Name"]
    """<p>The name given to the import job.</p>"""
    resource_type: NotRequired[
        "capo_lex_model_building_service.types.resource_type.ResourceType"
    ]
    """<p>The type of resource imported.</p>"""
    merge_strategy: NotRequired[
        "capo_lex_model_building_service.types.merge_strategy.MergeStrategy"
    ]
    """<p>The action taken when there was a conflict between an existing resource and a resource in the import file.</p>"""
    import_id: NotRequired["capo_lex_model_building_service.types.string.String"]
    """<p>The identifier for the specific import job.</p>"""
    import_status: NotRequired[
        "capo_lex_model_building_service.types.import_status.ImportStatus"
    ]
    """<p>The status of the import job. If the status is <code>FAILED</code>, you can get the reason for the failure from the <code>failureReason</code> field.</p>"""
    failure_reason: NotRequired[
        "capo_lex_model_building_service.types.string_list.StringList"
    ]
    """<p>A string that describes why an import job failed to complete.</p>"""
    created_date: NotRequired[
        "capo_lex_model_building_service.types.timestamp.Timestamp"
    ]
    """<p>A timestamp for the date and time that the import job was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetImportResponse:
    out: GetImportResponse = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("resourceType") is not None:
        import capo_lex_model_building_service.types.resource_type

        out["resource_type"] = (
            capo_lex_model_building_service.types.resource_type._deserialize_json(
                data["resourceType"]
            )
        )
    if data.get("mergeStrategy") is not None:
        import capo_lex_model_building_service.types.merge_strategy

        out["merge_strategy"] = (
            capo_lex_model_building_service.types.merge_strategy._deserialize_json(
                data["mergeStrategy"]
            )
        )
    if data.get("importId") is not None:
        out["import_id"] = data["importId"]
    if data.get("importStatus") is not None:
        import capo_lex_model_building_service.types.import_status

        out["import_status"] = (
            capo_lex_model_building_service.types.import_status._deserialize_json(
                data["importStatus"]
            )
        )
    if data.get("failureReason") is not None:
        import capo_lex_model_building_service.types.string_list

        out["failure_reason"] = (
            capo_lex_model_building_service.types.string_list._deserialize_json(
                data["failureReason"]
            )
        )
    if data.get("createdDate") is not None:
        import capo_lex_model_building_service.types.timestamp

        out["created_date"] = (
            capo_lex_model_building_service.types.timestamp._deserialize_json(
                data["createdDate"]
            )
        )
    return out
