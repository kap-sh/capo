"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#ImportSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.import_resource_type
    import capo_lex_models_v2.types.import_status
    import capo_lex_models_v2.types.imported_resource_id
    import capo_lex_models_v2.types.merge_strategy
    import capo_lex_models_v2.types.name
    import capo_lex_models_v2.types.timestamp


class ImportSummary(TypedDict, closed=True):
    import_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The unique identifier that Amazon Lex assigned to the import.</p>"""
    imported_resource_id: NotRequired[
        "capo_lex_models_v2.types.imported_resource_id.ImportedResourceId"
    ]
    """<p>The unique identifier that Amazon Lex assigned to the imported resource.</p>"""
    imported_resource_name: NotRequired["capo_lex_models_v2.types.name.Name"]
    """<p>The name that you gave the imported resource.</p>"""
    import_status: NotRequired["capo_lex_models_v2.types.import_status.ImportStatus"]
    """<p>The status of the resource. When the status is <code>Completed</code> the resource is ready to build.</p>"""
    merge_strategy: NotRequired["capo_lex_models_v2.types.merge_strategy.MergeStrategy"]
    """<p>The strategy used to merge existing bot or bot locale definitions with the imported definition.</p>"""
    creation_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>The date and time that the import was created.</p>"""
    last_updated_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>The date and time that the import was last updated.</p>"""
    imported_resource_type: NotRequired[
        "capo_lex_models_v2.types.import_resource_type.ImportResourceType"
    ]
    """<p>The type of resource that was imported.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ImportSummary:
    out: ImportSummary = {}  # type: ignore[typeddict-item]
    if data.get("importId") is not None:
        out["import_id"] = data["importId"]
    if data.get("importedResourceId") is not None:
        out["imported_resource_id"] = data["importedResourceId"]
    if data.get("importedResourceName") is not None:
        out["imported_resource_name"] = data["importedResourceName"]
    if data.get("importStatus") is not None:
        import capo_lex_models_v2.types.import_status

        out["import_status"] = capo_lex_models_v2.types.import_status._deserialize_json(
            data["importStatus"]
        )
    if data.get("mergeStrategy") is not None:
        import capo_lex_models_v2.types.merge_strategy

        out["merge_strategy"] = (
            capo_lex_models_v2.types.merge_strategy._deserialize_json(
                data["mergeStrategy"]
            )
        )
    if data.get("creationDateTime") is not None:
        import capo_lex_models_v2.types.timestamp

        out["creation_date_time"] = (
            capo_lex_models_v2.types.timestamp._deserialize_json(
                data["creationDateTime"]
            )
        )
    if data.get("lastUpdatedDateTime") is not None:
        import capo_lex_models_v2.types.timestamp

        out["last_updated_date_time"] = (
            capo_lex_models_v2.types.timestamp._deserialize_json(
                data["lastUpdatedDateTime"]
            )
        )
    if data.get("importedResourceType") is not None:
        import capo_lex_models_v2.types.import_resource_type

        out["imported_resource_type"] = (
            capo_lex_models_v2.types.import_resource_type._deserialize_json(
                data["importedResourceType"]
            )
        )
    return out
