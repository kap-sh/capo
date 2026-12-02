"""Generated from Smithy shape ``com.amazonaws.context#OntologyIssueCode``."""

from typing import TypeAlias

"""<p>A code that identifies why AWS Context rejected an uploaded ontology, or which construct it could not fully represent in the derived template or in the draft of an induced ontology. The code is 1–64 characters of uppercase letters, digits, and underscores, and starts with a letter (<code>[A-Z][A-Z0-9_]*</code>).</p> <p>The code is an open string, not an enum. AWS Context can add codes, so your client must handle a code that it does not recognize and must not switch exhaustively on it. Codes emitted at the time of writing include the following. The list is illustrative and can change: <code>RDF_PARSE_ERROR</code>, <code>UNSAFE_RDF</code>, <code>LIMIT_EXCEEDED</code>, <code>NO_CLASSES</code>, <code>UNMAPPABLE_CLASS</code>, <code>UNMAPPABLE_PROPERTY</code>, <code>UNSUPPORTED_DATATYPE</code>, <code>SYNTHESIZED_NODE_ID</code>, <code>NO_EMBEDDING_TEXT</code>, and <code>DERIVED_TEMPLATE_INVALID</code>.</p>"""
OntologyIssueCode: TypeAlias = str
