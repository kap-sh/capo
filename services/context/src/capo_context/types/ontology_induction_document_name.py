"""Generated from Smithy shape ``com.amazonaws.context#OntologyInductionDocumentName``."""

from typing import TypeAlias

r"""<p>The name of an input document. It only labels the document: the document's type is its <code>contentType</code>, whatever the name ends in. At most 255 characters, with no <code>/</code>, <code>\</code> or control character, and not <code>.</code> or <code>..</code>. A name must be valid Unicode text: one that holds an unpaired surrogate (U+D800 to U+DFFF) is refused.</p>"""
OntologyInductionDocumentName: TypeAlias = str
