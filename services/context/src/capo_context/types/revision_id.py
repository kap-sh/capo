"""Generated from Smithy shape ``com.amazonaws.context#RevisionId``."""

from typing import TypeAlias

r"""<p>An opaque revision of a resource policy. A write that changes the policy generates a new one. A write of an identical policy keeps the current one. Pass it back as <code>expectedRevisionId</code> to make a write conditional on the current revision. Printable ASCII (<code>^[\x21-\x7E]+$</code>), 1 to 255 characters.</p>"""
RevisionId: TypeAlias = str
