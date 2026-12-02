"""Generated from Smithy shape ``com.amazonaws.context#OntologyStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>Lifecycle state of an ontology. Every ontology that CreateOntology makes is PUBLISHED. An ontology that an induction makes is created DRAFT, when the induction becomes DRAFT. A DRAFT ontology stays a draft until you publish it in the AWS Context console, and GetOntology returns its draft until then. PUBLISHED never changes again. The induction's own run states are on OntologyInductionStatus. Only a PUBLISHED ontology can be used: mapped in an agent context, used as a seed, or given new versions.</p>"""
OntologyStatus: TypeAlias = Literal[
    "DRAFT",
    "PUBLISHED",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: OntologyStatus) -> str:
    return value


def deserialize_cbor(data: str) -> OntologyStatus:
    return cast(OntologyStatus, data)
