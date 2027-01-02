"""Generated from Smithy shape ``com.amazonaws.context#TaskInputConfigurationSummary``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_context.errors import DeserializationError
from capo_context.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_context.types.import_data_dictionary_task_summary
    import capo_context.types.import_ontology_task_summary
    import capo_context.types.import_verified_queries_task_summary


class TaskInputConfigurationSummaryImportDataDictionaryMember(TypedDict, closed=True):
    importDataDictionary: "capo_context.types.import_data_dictionary_task_summary.ImportDataDictionaryTaskSummary"


class TaskInputConfigurationSummaryImportVerifiedQueriesMember(TypedDict, closed=True):
    importVerifiedQueries: "capo_context.types.import_verified_queries_task_summary.ImportVerifiedQueriesTaskSummary"


class TaskInputConfigurationSummaryImportOntologyMember(TypedDict, closed=True):
    importOntology: (
        "capo_context.types.import_ontology_task_summary.ImportOntologyTaskSummary"
    )


TaskInputConfigurationSummary: TypeAlias = (
    TaskInputConfigurationSummaryImportDataDictionaryMember
    | TaskInputConfigurationSummaryImportVerifiedQueriesMember
    | TaskInputConfigurationSummaryImportOntologyMember
    | UnknownUnionMember
)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> TaskInputConfigurationSummary:
    if data.get("importDataDictionary") is not None:
        import capo_context.types.import_data_dictionary_task_summary

        return {
            "importDataDictionary": capo_context.types.import_data_dictionary_task_summary._deserialize_cbor(
                data["importDataDictionary"]
            )
        }
    elif data.get("importVerifiedQueries") is not None:
        import capo_context.types.import_verified_queries_task_summary

        return {
            "importVerifiedQueries": capo_context.types.import_verified_queries_task_summary._deserialize_cbor(
                data["importVerifiedQueries"]
            )
        }
    elif data.get("importOntology") is not None:
        import capo_context.types.import_ontology_task_summary

        return {
            "importOntology": capo_context.types.import_ontology_task_summary._deserialize_cbor(
                data["importOntology"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "TaskInputConfigurationSummary: no recognized variant key"
        )


def _redact_sensitive(value: TaskInputConfigurationSummary) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "importDataDictionary" in value:
        import capo_context.types.import_data_dictionary_task_summary

        out["importDataDictionary"] = (
            capo_context.types.import_data_dictionary_task_summary._redact_sensitive(
                value["importDataDictionary"]
            )
        )
    if "importVerifiedQueries" in value:
        import capo_context.types.import_verified_queries_task_summary

        out["importVerifiedQueries"] = (
            capo_context.types.import_verified_queries_task_summary._redact_sensitive(
                value["importVerifiedQueries"]
            )
        )
    return out
