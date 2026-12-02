"""Generated from Smithy shape ``com.amazonaws.context#CurationPolicyVersionString``."""

from typing import TypeAlias

"""<p>A published version number, as a decimal string ("1", "2", and so on). Each CreateCurationPolicyVersion call creates the next version as an immutable snapshot. Distinct from the working copy's <code>revisionId</code>, which is an opaque token. Absent on a policy that has never been published.</p>"""
CurationPolicyVersionString: TypeAlias = str
