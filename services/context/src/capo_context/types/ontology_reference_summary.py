"""Generated from Smithy shape ``com.amazonaws.context#OntologyReferenceSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.ontology_arn
    import capo_context.types.ontology_version_string


class OntologyReferenceSummary(TypedDict, closed=True):
    ontology_arn: "capo_context.types.ontology_arn.OntologyArn"
    """<p>The Amazon Resource Name (ARN) of the ontology to import.</p>"""
    ontology_version: NotRequired[
        "capo_context.types.ontology_version_string.OntologyVersionString"
    ]
    """<p>The ontology version, as requested. Absent if the request omitted it, in which case the task imported the default version at the time the import ran.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: OntologyReferenceSummary) -> dict:
    out: dict = {}
    out["ontologyArn"] = value["ontology_arn"]
    if "ontology_version" in value:
        out["ontologyVersion"] = value["ontology_version"]
    return out


def deserialize_cbor(data: dict) -> OntologyReferenceSummary:
    out: OntologyReferenceSummary = {}  # type: ignore[typeddict-item]
    if data.get("ontologyArn") is not None:
        out["ontology_arn"] = data["ontologyArn"]
    else:
        out["ontology_arn"] = ""
    if data.get("ontologyVersion") is not None:
        out["ontology_version"] = data["ontologyVersion"]
    return out
