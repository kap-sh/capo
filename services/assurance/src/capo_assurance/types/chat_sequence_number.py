"""Generated from Smithy shape ``com.amazonaws.assurance#ChatSequenceNumber``."""

from typing import TypeAlias

"""<p>The sequence number of the most recent message in a session. Pass the last value that you received so that the operation can detect conflicting writes, such as two users who reply in the same session at the same time.</p>"""
ChatSequenceNumber: TypeAlias = int
