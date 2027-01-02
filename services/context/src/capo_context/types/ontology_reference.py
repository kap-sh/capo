"""Generated from Smithy shape ``com.amazonaws.context#OntologyReference``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.ontology_identifier
    import capo_context.types.ontology_version_string


class OntologyReference(TypedDict, closed=True):
    ontology_id: "capo_context.types.ontology_identifier.OntologyIdentifier"
    """<p>An ontology ID or ARN, in the account that owns the agent context.</p>"""
    ontology_version: NotRequired[
        "capo_context.types.ontology_version_string.OntologyVersionString"
    ]
    """<p>The ontology version to import. If you omit it, the task imports the ontology's default version at the time the import runs.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: OntologyReference) -> dict:
    out: dict = {}
    out["ontologyId"] = value["ontology_id"]
    if "ontology_version" in value:
        out["ontologyVersion"] = value["ontology_version"]
    return out
