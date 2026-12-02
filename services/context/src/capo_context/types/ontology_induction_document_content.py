"""Generated from Smithy shape ``com.amazonaws.context#OntologyInductionDocumentContent``."""

from typing import TypeAlias

"""<p>The bytes of an inline input document of the type that <code>contentType</code> specifies, 1–10,485,760 bytes (10 MiB). The document can be one of the following:</p> <ul> <li> <p>A PDF.</p> </li> <li> <p>Plain text, Markdown, CSV, JSON, or YAML in UTF-8.</p> </li> <li> <p>A Word document that isn't encrypted with a password to open or protected by information rights management (IRM), and, for DOCX, contains no macros.</p> </li> <li> <p>HTML.</p> </li> </ul> <p> <code>StartOntologyInduction</code> refuses bytes that aren't a real document of that type. The induction reads plain text, Markdown, CSV, JSON, and YAML as they are, and extracts the text of a PDF, Word, or HTML document. It reads HTML that is valid UTF-8 as UTF-8, and other HTML in the character set that the document declares. The induction skips a document that it can't read, such as a damaged one, and reads at most the first 2,000,000 characters of a document's text.</p>"""
OntologyInductionDocumentContent: TypeAlias = bytes


# --- rpcv2Cbor ser/de ---
def serialize_cbor(
    value: OntologyInductionDocumentContent,
) -> OntologyInductionDocumentContent:
    return value


def deserialize_cbor(
    data: OntologyInductionDocumentContent,
) -> OntologyInductionDocumentContent:
    return data
