"""Generated from Smithy shape ``com.amazonaws.iam#contextProviderTargetKeyType``."""

from typing import TypeAlias

"""<p>Contains a target trusted context key for a trusted identity propagation context provider. The value can be from 1 to 128 characters in length.</p> <p>The key can contain only ASCII letters (A-Z, a-z), numbers (0-9), single spaces, and the following characters: <code>_ . : / = + - @ #</code>. It can't start or end with a space or contain two spaces in a row.</p>"""
contextProviderTargetKeyType: TypeAlias = str
