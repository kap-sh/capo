"""Generated from Smithy shape ``com.amazonaws.context#ConnectionArnString``."""

from typing import TypeAlias

"""<p>The ARN of a connection. The ARN has a partition (<code>aws</code>, <code>aws-cn</code>, or <code>aws-us-gov</code>), a Region of up to 32 characters, an account of exactly 12 digits, and the resource path <code>connection/</code> followed by an ID of lowercase letters and digits in single-hyphen-separated runs.</p>"""
ConnectionArnString: TypeAlias = str
