"""Generated from Smithy shape ``com.amazonaws.context#OntologyInductionArn``."""

from typing import TypeAlias

"""<p>The canonical ARN of an ontology induction. An induction has its own resource type, <code>ontology-induction</code>, so an IAM policy on <code>ontology/*</code> does not cover it. The ID is <code>oi-</code> followed by lowercase letters and digits in single-hyphen-separated runs.</p>"""
OntologyInductionArn: TypeAlias = str
