"""Generated from Smithy shape ``com.amazonaws.context#ResourcePolicyResourceArn``."""

from typing import TypeAlias

"""<p>The ARN of the resource that a resource-based policy is attached to. Only agent contexts support resource-based policies. The ARN contains the partition, the <code>context</code> service, the Region, a 12-digit account, and <code>agent-context/&lt;id&gt;</code>, where the ID is lowercase letters and digits in single-hyphen-separated runs (<code>^[a-z0-9]+(-[a-z0-9]+)*$</code>).</p>"""
ResourcePolicyResourceArn: TypeAlias = str
