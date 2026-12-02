"""Generated from Smithy shape ``com.amazonaws.context#GetOntologyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.ontology_identifier
    import capo_context.types.ontology_source_format
    import capo_context.types.ontology_version_string


class GetOntologyRequest(TypedDict, closed=True):
    ontology_id: "capo_context.types.ontology_identifier.OntologyIdentifier"
    """<p>The ontology to return, by its ID or ARN (see <code>OntologyIdentifier</code>).</p>"""
    version: NotRequired[
        "capo_context.types.ontology_version_string.OntologyVersionString"
    ]
    """<p>The version to return, in MAJOR.MINOR.PATCH form, for example <code>1.0.0</code>. If you omit it, GetOntology returns the current default version.</p>"""
    source_format: NotRequired[
        "capo_context.types.ontology_source_format.OntologySourceFormat"
    ]
    """<p>Return the version's source document in <code>source</code>, in this format, in place of the template. The response then has no <code>template</code>. The format must be the version's <code>sourceFormat</code>. On a <code>DRAFT</code> ontology, GetOntology returns the draft, with or without <code>version</code> (its only version is 1.0.0). If the ontology is AWS managed, whose source is never returned, or the version has no source document, the request fails with <code>ValidationException</code>. If you omit it, the response has the template and no source.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetOntologyRequest) -> dict:
    out: dict = {}
    out["ontologyId"] = value["ontology_id"]
    if "version" in value:
        out["version"] = value["version"]
    if "source_format" in value:
        import capo_context.types.ontology_source_format

        out["sourceFormat"] = capo_context.types.ontology_source_format.serialize_cbor(
            value["source_format"]
        )
    return out


def deserialize_cbor(data: dict) -> GetOntologyRequest:
    out: GetOntologyRequest = {}  # type: ignore[typeddict-item]
    if data.get("ontologyId") is not None:
        out["ontology_id"] = data["ontologyId"]
    else:
        out["ontology_id"] = ""
    if data.get("version") is not None:
        out["version"] = data["version"]
    if data.get("sourceFormat") is not None:
        import capo_context.types.ontology_source_format

        out["source_format"] = (
            capo_context.types.ontology_source_format.deserialize_cbor(
                data["sourceFormat"]
            )
        )
    return out
