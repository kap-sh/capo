"""Generated from Smithy shape ``com.amazonaws.context#OntologyInductionStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The lifecycle status of an ontology induction. Valid values:</p> <ul> <li> <p> <code>INDUCING</code> - The induction is running. This is the initial status.</p> </li> <li> <p> <code>DRAFT</code> - The induction succeeded and created its ontology as <code>DRAFT</code>, which stays a draft until you publish it in the AWS Context console. The induction stays <code>DRAFT</code> after the ontology is <code>PUBLISHED</code>.</p> </li> <li> <p> <code>FAILED</code> - The induction failed. <code>GetOntologyInduction</code> returns the reason in <code>failure</code>. A run that stops in any way other than <code>CancelOntologyInduction</code> ends <code>FAILED</code> with the reason <code>RUN_STOPPED</code>.</p> </li> <li> <p> <code>CANCELLED</code> - <code>CancelOntologyInduction</code> canceled the induction while it was <code>INDUCING</code>.</p> </li> </ul> <p>The status only moves forward. <code>DRAFT</code>, <code>FAILED</code>, and <code>CANCELLED</code> are final. A <code>FAILED</code> or <code>CANCELLED</code> induction has no ontology.</p>"""
OntologyInductionStatus: TypeAlias = Literal[
    "INDUCING",
    "DRAFT",
    "FAILED",
    "CANCELLED",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: OntologyInductionStatus) -> str:
    return value


def deserialize_cbor(data: str) -> OntologyInductionStatus:
    return cast(OntologyInductionStatus, data)
