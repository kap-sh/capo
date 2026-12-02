"""Generated from Smithy shape ``com.amazonaws.context#EdgeTypeName``."""

from typing import TypeAlias

"""<p>The name of an ontology edge type: one or more segments of uppercase letters, digits, and underscores, each starting with a letter and separated by <code>::</code>, for example <code>WORKS_ON</code> or <code>AWS::BEDROCK_KNOWLEDGE_BASE::WORKS_ON</code>. Up to 128 characters. A traversal <code>edgeTypes</code> filter accepts the <code>::</code> form, so it can name any edge type that AWS Context ingests.</p>"""
EdgeTypeName: TypeAlias = str
