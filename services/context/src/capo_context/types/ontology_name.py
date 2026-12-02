"""Generated from Smithy shape ``com.amazonaws.context#OntologyName``."""

from typing import TypeAlias

"""<p>The display name of an ontology, for example <code>Sales Org</code>. The name does not need to be unique, and you can rename the ontology in the AWS Context console. The ontology ID, which AWS Context assigns, identifies the ontology. 1–128 characters. The name can contain interior spaces, but it must start and end with a character that is not whitespace or a control character, and it cannot contain control characters. AWS Context stores the name exactly as given, without trimming, and compares it exactly when it checks a retried idempotent request.</p>"""
OntologyName: TypeAlias = str
