"""Generated from Smithy shape ``com.amazonaws.context#TaskInputConfiguration``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_context.errors import DeserializationError, SerializationError
from capo_context.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_context.types.import_data_dictionary_task_configuration
    import capo_context.types.import_ontology_task_configuration
    import capo_context.types.import_verified_queries_task_configuration


class TaskInputConfigurationImportDataDictionaryMember(TypedDict, closed=True):
    importDataDictionary: "capo_context.types.import_data_dictionary_task_configuration.ImportDataDictionaryTaskConfiguration"


class TaskInputConfigurationImportVerifiedQueriesMember(TypedDict, closed=True):
    importVerifiedQueries: "capo_context.types.import_verified_queries_task_configuration.ImportVerifiedQueriesTaskConfiguration"


class TaskInputConfigurationImportOntologyMember(TypedDict, closed=True):
    importOntology: "capo_context.types.import_ontology_task_configuration.ImportOntologyTaskConfiguration"


TaskInputConfiguration: TypeAlias = (
    TaskInputConfigurationImportDataDictionaryMember
    | TaskInputConfigurationImportVerifiedQueriesMember
    | TaskInputConfigurationImportOntologyMember
    | UnknownUnionMember
)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TaskInputConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"TaskInputConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "importDataDictionary" in value:
        import capo_context.types.import_data_dictionary_task_configuration

        return {
            "importDataDictionary": capo_context.types.import_data_dictionary_task_configuration.serialize_cbor(
                value["importDataDictionary"]
            )
        }
    elif "importVerifiedQueries" in value:
        import capo_context.types.import_verified_queries_task_configuration

        return {
            "importVerifiedQueries": capo_context.types.import_verified_queries_task_configuration.serialize_cbor(
                value["importVerifiedQueries"]
            )
        }
    elif "importOntology" in value:
        import capo_context.types.import_ontology_task_configuration

        return {
            "importOntology": capo_context.types.import_ontology_task_configuration.serialize_cbor(
                value["importOntology"]
            )
        }
    else:
        raise SerializationError("TaskInputConfiguration: no variant present")


def deserialize_cbor(data: dict) -> TaskInputConfiguration:
    if data.get("importDataDictionary") is not None:
        import capo_context.types.import_data_dictionary_task_configuration

        return {
            "importDataDictionary": capo_context.types.import_data_dictionary_task_configuration.deserialize_cbor(
                data["importDataDictionary"]
            )
        }
    elif data.get("importVerifiedQueries") is not None:
        import capo_context.types.import_verified_queries_task_configuration

        return {
            "importVerifiedQueries": capo_context.types.import_verified_queries_task_configuration.deserialize_cbor(
                data["importVerifiedQueries"]
            )
        }
    elif data.get("importOntology") is not None:
        import capo_context.types.import_ontology_task_configuration

        return {
            "importOntology": capo_context.types.import_ontology_task_configuration.deserialize_cbor(
                data["importOntology"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("TaskInputConfiguration: no recognized variant key")


def redact_sensitive(value: TaskInputConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "importDataDictionary" in value:
        import capo_context.types.import_data_dictionary_task_configuration

        out["importDataDictionary"] = (
            capo_context.types.import_data_dictionary_task_configuration.redact_sensitive(
                value["importDataDictionary"]
            )
        )
    if "importVerifiedQueries" in value:
        import capo_context.types.import_verified_queries_task_configuration

        out["importVerifiedQueries"] = (
            capo_context.types.import_verified_queries_task_configuration.redact_sensitive(
                value["importVerifiedQueries"]
            )
        )
    return out
