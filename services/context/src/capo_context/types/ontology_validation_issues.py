"""Generated from Smithy shape ``com.amazonaws.context#OntologyValidationIssues``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.ontology_validation_issue

OntologyValidationIssues: TypeAlias = list[
    "capo_context.types.ontology_validation_issue.OntologyValidationIssue"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: OntologyValidationIssues) -> list:
    import capo_context.types.ontology_validation_issue

    out: list = []
    for item in value:
        out.append(capo_context.types.ontology_validation_issue.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> OntologyValidationIssues:
    import capo_context.types.ontology_validation_issue

    out: OntologyValidationIssues = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.ontology_validation_issue.deserialize_cbor(item))
    return out


def redact_sensitive(value: OntologyValidationIssues) -> list[Any]:
    import capo_context.types.ontology_validation_issue

    return [
        capo_context.types.ontology_validation_issue.redact_sensitive(item)
        for item in value
    ]
