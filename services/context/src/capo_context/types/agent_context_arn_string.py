"""Generated from Smithy shape ``com.amazonaws.context#AgentContextArnString``."""

from typing import TypeAlias

"""<p>The Amazon Resource Name (ARN) of an agent context. The ARN has the following parts:</p> <ul> <li> <p>A partition: <code>aws</code>, <code>aws-cn</code>, or <code>aws-us-gov</code>.</p> </li> <li> <p>A Region of up to 32 characters.</p> </li> <li> <p>An account of exactly 12 digits.</p> </li> <li> <p>The resource path <code>agent-context/</code>.</p> </li> <li> <p>An ID of lowercase letters and digits in single-hyphen-separated runs.</p> </li> </ul> <p>This matches the public agent context ID format.</p>"""
AgentContextArnString: TypeAlias = str
