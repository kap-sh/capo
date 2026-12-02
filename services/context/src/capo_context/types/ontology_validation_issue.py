"""Generated from Smithy shape ``com.amazonaws.context#OntologyValidationIssue``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.ontology_issue_code
    import capo_context.types.ontology_validation_issue_message
    import capo_context.types.ontology_validation_issue_subject


class OntologyValidationIssue(TypedDict, closed=True):
    code: "capo_context.types.ontology_issue_code.OntologyIssueCode"
    """<p>A code that identifies the issue, such as <code>RDF_PARSE_ERROR</code> or <code>UNMAPPABLE_CLASS</code>. New codes can be added, so handle a code that you don't recognize.</p>"""
    message: "capo_context.types.ontology_validation_issue_message.OntologyValidationIssueMessage"
    """<p>A human-readable description of the issue.</p>"""
    line: NotRequired["int"]
    """<p>1-based line in the uploaded source, when the failure is attributable to a specific triple.</p>"""
    subject: NotRequired[
        "capo_context.types.ontology_validation_issue_subject.OntologyValidationIssueSubject"
    ]
    """<p>What the issue is about, when attributable. From an ontology operation, such as GetOntology: the offending subject/predicate IRI. In the draft of an induced ontology, the IRI of a term.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: OntologyValidationIssue) -> dict:
    out: dict = {}
    out["code"] = value["code"]
    out["message"] = value["message"]
    if "line" in value:
        out["line"] = value["line"]
    if "subject" in value:
        out["subject"] = value["subject"]
    return out


def deserialize_cbor(data: dict) -> OntologyValidationIssue:
    out: OntologyValidationIssue = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        out["code"] = data["code"]
    else:
        out["code"] = ""
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("line") is not None:
        out["line"] = data["line"]
    if data.get("subject") is not None:
        out["subject"] = data["subject"]
    return out


def redact_sensitive(value: OntologyValidationIssue) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "message" in value:
        out["message"] = "*** Sensitive Data Redacted ***"
    if "subject" in value:
        out["subject"] = "*** Sensitive Data Redacted ***"
    return out
