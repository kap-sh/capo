"""Generated from Smithy shape ``com.amazonaws.iam#contextProviderSourceKeyType``."""

from typing import TypeAlias

"""<p>Contains a source key for a trusted identity propagation context provider. The value can be from 1 to 128 characters in length.</p> <p>The key can contain only ASCII letters (A-Z, a-z), numbers (0-9), single spaces, and the following characters: <code>_ . : / = + - @ #</code>. It can't start or end with a space or contain two spaces in a row.</p>"""
contextProviderSourceKeyType: TypeAlias = str
