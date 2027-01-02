"""Generated from Smithy shape ``com.amazonaws.context#OntologySourceFormat``."""

from typing import Literal, TypeAlias, cast

"""<p>The format of an uploaded ontology source document. Turtle (<code>TURTLE</code>) is the only supported value.</p>"""
OntologySourceFormat: TypeAlias = Literal["TURTLE",]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: OntologySourceFormat) -> str:
    return value


def _deserialize_cbor(data: str) -> OntologySourceFormat:
    return cast(OntologySourceFormat, data)
