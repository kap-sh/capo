"""Generated from Smithy shape ``com.amazonaws.coda#Arn``."""

from typing import TypeAlias

"""<p>The ARN of an IAM CODA resource. The account segment of the ARN identifies the owner: <code>aws</code> for an Amazon Web Services managed resource, or a 12-digit account ID for a resource that a service provider owns. Tagging operations fail for an ARN whose account segment is not an account ID.</p>"""
Arn: TypeAlias = str
