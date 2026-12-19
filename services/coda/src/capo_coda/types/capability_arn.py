"""Generated from Smithy shape ``com.amazonaws.coda#CapabilityArn``."""

from typing import TypeAlias

"""<p>The Amazon Resource Name (ARN) of a capability. The account segment of the ARN identifies the owner: <code>aws</code> for an Amazon Web Services managed capability, or a 12-digit account ID for a capability that a service provider owns. Examples: <code>arn:aws:coda::aws:capability/awsexamplecapability1</code> and <code>arn:aws:coda::111122223333:capability/examplecapability1</code> </p>"""
CapabilityArn: TypeAlias = str
