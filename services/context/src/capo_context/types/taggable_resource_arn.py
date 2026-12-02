"""Generated from Smithy shape ``com.amazonaws.context#TaggableResourceArn``."""

from typing import TypeAlias

"""<p>The ARN of a taggable AWS Context resource: an agent context, connection, curation policy, customer-owned ontology, or ontology induction, for example <code>arn:aws:context:us-east-1:111122223333:agent-context/ac-a1b2c3d4</code>. The service checks that the resource is active and belongs to your account. Every ID is lowercase letters and digits in single-hyphen-separated runs, and induction IDs start with <code>oi-</code>.</p>"""
TaggableResourceArn: TypeAlias = str
