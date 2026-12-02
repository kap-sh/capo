"""Generated from Smithy shape ``com.amazonaws.context#OntologyInductionIdentifier``."""

from typing import TypeAlias

"""<p>Identifies an ontology induction, by its <code>oi-</code> ID (resolved in your account) or its full ARN. Inductions are always customer-owned, so an ARN always includes the 12-digit account.</p> <p>The <code>oi-</code> prefix keeps an ontology ID from being accepted where an induction ID is expected. The ID is <code>oi-</code> followed by lowercase letters and digits in single-hyphen-separated runs.</p>"""
OntologyInductionIdentifier: TypeAlias = str
