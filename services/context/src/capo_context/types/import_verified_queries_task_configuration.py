"""Generated from Smithy shape ``com.amazonaws.context#ImportVerifiedQueriesTaskConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.input_document_list


class ImportVerifiedQueriesTaskConfiguration(TypedDict, closed=True):
    documents: "capo_context.types.input_document_list.InputDocumentList"
    """<p>The documents to import the verified queries from, sent inline: 1–10 documents of type <code>SQL</code>, <code>CSV</code>, <code>JSON</code>, or <code>TXT</code>, with at most 10,485,760 bytes (10 MiB) of content in total.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ImportVerifiedQueriesTaskConfiguration) -> dict:
    out: dict = {}
    import capo_context.types.input_document_list

    out["documents"] = capo_context.types.input_document_list._serialize_cbor(
        value["documents"]
    )
    return out


def _redact_sensitive(value: ImportVerifiedQueriesTaskConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "documents" in value:
        import capo_context.types.input_document_list

        out["documents"] = capo_context.types.input_document_list._redact_sensitive(
            value["documents"]
        )
    return out
