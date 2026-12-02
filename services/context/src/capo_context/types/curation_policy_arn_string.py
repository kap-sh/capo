"""Generated from Smithy shape ``com.amazonaws.context#CurationPolicyArnString``."""

from typing import TypeAlias

"""<p>The canonical ARN of a curation policy. It contains the partition (<code>aws</code>, <code>aws-cn</code>, or <code>aws-us-gov</code>), the <code>context</code> service, the Region, a 12-digit account, and <code>curation-policy/&lt;id&gt;</code>, where the ID is lowercase letters and digits in single-hyphen-separated runs.</p>"""
CurationPolicyArnString: TypeAlias = str
