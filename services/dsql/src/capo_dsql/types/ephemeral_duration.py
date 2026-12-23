"""Generated from Smithy shape ``com.amazonaws.dsql#EphemeralDuration``."""

from typing import TypeAlias

"""<p>The amount of time that an ephemeral cluster exists before Aurora DSQL deletes it automatically, as an ISO 8601 duration such as <code>PT12H</code>, <code>P3D</code>, or <code>P1W</code>. The maximum is 7 days.</p>"""
EphemeralDuration: TypeAlias = str
