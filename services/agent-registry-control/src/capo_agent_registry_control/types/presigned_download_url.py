"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#PresignedDownloadUrl``."""

from typing import TypeAlias

"""<p>A presigned URL that downloads a stored file until the URL expires. It's a bearer credential. Anyone who has the URL can download the file, so don't log, store, or share it.</p>"""
PresignedDownloadUrl: TypeAlias = str
