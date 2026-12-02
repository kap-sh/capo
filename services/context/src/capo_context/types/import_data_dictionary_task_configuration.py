"""Generated from Smithy shape ``com.amazonaws.context#ImportDataDictionaryTaskConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.input_document_list


class ImportDataDictionaryTaskConfiguration(TypedDict, closed=True):
    documents: "capo_context.types.input_document_list.InputDocumentList"
    """<p>The documents to import the data dictionary from, sent inline: 1–10 documents of type <code>CSV</code>, <code>JSON</code>, <code>YAML</code>, or <code>MARKDOWN</code>, with at most 10,485,760 bytes (10 MiB) of content in total.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ImportDataDictionaryTaskConfiguration) -> dict:
    out: dict = {}
    import capo_context.types.input_document_list

    out["documents"] = capo_context.types.input_document_list.serialize_cbor(
        value["documents"]
    )
    return out


def deserialize_cbor(data: dict) -> ImportDataDictionaryTaskConfiguration:
    out: ImportDataDictionaryTaskConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("documents") is not None:
        import capo_context.types.input_document_list

        out["documents"] = capo_context.types.input_document_list.deserialize_cbor(
            data["documents"]
        )
    else:
        out["documents"] = []
    return out


def redact_sensitive(value: ImportDataDictionaryTaskConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "documents" in value:
        import capo_context.types.input_document_list

        out["documents"] = capo_context.types.input_document_list.redact_sensitive(
            value["documents"]
        )
    return out
