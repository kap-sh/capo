"""Generated from Smithy shape ``com.amazonaws.context#CurationPolicyRevision``."""

from typing import TypeAlias

r"""<p>An opaque revision token for a curation policy's working copy. AWS Context generates it and compares it exactly. Printable ASCII (<code>^[\x21-\x7E]+$</code>), 1 to 64 characters. It isn't a resource ID.</p>"""
CurationPolicyRevision: TypeAlias = str
