"""Generated from Smithy shape ``com.amazonaws.lambda#DocumentDBEventSourceConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.collection_name
    import capo_lambda.types.database_name
    import capo_lambda.types.full_document


class DocumentDBEventSourceConfig(TypedDict, closed=True):
    database_name: NotRequired["capo_lambda.types.database_name.DatabaseName"]
    """<p> The name of the database to consume within the DocumentDB cluster. </p>"""
    collection_name: NotRequired["capo_lambda.types.collection_name.CollectionName"]
    """<p> The name of the collection to consume within the database. If you do not specify a collection, Lambda consumes all collections. </p>"""
    full_document: NotRequired["capo_lambda.types.full_document.FullDocument"]
    """<p> Determines what DocumentDB sends to your event stream during document update operations. If set to UpdateLookup, DocumentDB sends a delta describing the changes, along with a copy of the entire document. Otherwise, DocumentDB sends only a partial document that contains the changes. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DocumentDBEventSourceConfig) -> dict:
    out: dict = {}
    if "database_name" in value:
        out["DatabaseName"] = value["database_name"]
    if "collection_name" in value:
        out["CollectionName"] = value["collection_name"]
    if "full_document" in value:
        import capo_lambda.types.full_document

        out["FullDocument"] = capo_lambda.types.full_document._serialize_json(
            value["full_document"]
        )
    return out


def _deserialize_json(data: dict) -> DocumentDBEventSourceConfig:
    out: DocumentDBEventSourceConfig = {}  # type: ignore[typeddict-item]
    if data.get("DatabaseName") is not None:
        out["database_name"] = data["DatabaseName"]
    if data.get("CollectionName") is not None:
        out["collection_name"] = data["CollectionName"]
    if data.get("FullDocument") is not None:
        import capo_lambda.types.full_document

        out["full_document"] = capo_lambda.types.full_document._deserialize_json(
            data["FullDocument"]
        )
    return out
