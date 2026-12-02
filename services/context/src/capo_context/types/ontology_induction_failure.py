"""Generated from Smithy shape ``com.amazonaws.context#OntologyInductionFailure``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.ontology_induction_failure_code_string
    import capo_context.types.ontology_induction_failure_message


class OntologyInductionFailure(TypedDict, closed=True):
    code: "capo_context.types.ontology_induction_failure_code_string.OntologyInductionFailureCodeString"
    """<p>A code that identifies why the induction failed. Codes include the following:</p> <ul> <li> <p> <code>INPUT_UNREADABLE</code> - AWS Context couldn't read an uploaded document.</p> </li> <li> <p> <code>TOO_MANY_DOCUMENTS</code> - The request has more documents than one induction accepts.</p> </li> <li> <p> <code>SEED_INVALID</code> - The seed ontology's source document was deleted, is larger than 400,000 bytes, or doesn't parse.</p> </li> <li> <p> <code>FRAGMENT_EMPTY</code> - The induction found nothing to induce in the documents, and there is no seed to start from.</p> </li> <li> <p> <code>FRAGMENT_FAILED</code> - Inducing from a document failed after retries.</p> </li> <li> <p> <code>DOCUMENT_FILTERED</code> - The model that drafts the ontology refused to process a document.</p> </li> <li> <p> <code>MERGE_FAILED</code> - Merging the results from the documents failed after retries.</p> </li> <li> <p> <code>INDUCED_TOO_LARGE</code> - The draft is larger than the maximum size of an ontology.</p> </li> <li> <p> <code>DRAFT_WRITE_FAILED</code> - AWS Context couldn't save the draft.</p> </li> <li> <p> <code>TIMED_OUT</code> - The induction didn't finish within its time limit.</p> </li> <li> <p> <code>RUN_STOPPED</code> - The run stopped before it finished.</p> </li> </ul> <p>If AWS Context rejects the induced draft, <code>code</code> is the code that CreateOntology reports for the same problem (see <code>OntologyIssueCode</code>), for example <code>RDF_PARSE_ERROR</code> or <code>NO_CLASSES</code>.</p> <p>For <code>INPUT_UNREADABLE</code>, <code>TOO_MANY_DOCUMENTS</code>, <code>SEED_INVALID</code>, <code>FRAGMENT_EMPTY</code>, <code>DOCUMENT_FILTERED</code>, and <code>INDUCED_TOO_LARGE</code>, fix the input, and then start a new induction. For the other codes, start a new induction with the same input. New codes can be added, so handle a code that you don't recognize. Use <code>code</code>, not <code>message</code>, to decide how to respond.</p>"""
    message: "capo_context.types.ontology_induction_failure_message.OntologyInductionFailureMessage"
    """<p>A human-readable description of why the induction failed. Use <code>code</code>, not <code>message</code>, to decide how to respond.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: OntologyInductionFailure) -> dict:
    out: dict = {}
    out["code"] = value["code"]
    out["message"] = value["message"]
    return out


def deserialize_cbor(data: dict) -> OntologyInductionFailure:
    out: OntologyInductionFailure = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        out["code"] = data["code"]
    else:
        out["code"] = ""
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out


def redact_sensitive(value: OntologyInductionFailure) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "message" in value:
        out["message"] = "*** Sensitive Data Redacted ***"
    return out
