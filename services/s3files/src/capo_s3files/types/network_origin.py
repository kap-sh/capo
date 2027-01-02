"""Generated from Smithy shape ``com.amazonaws.s3files#NetworkOrigin``."""

from typing import Literal, TypeAlias

"""<p>Indicates whether the client connects to the file system from within the Amazon Web Services Cloud (<code>AWS_NETWORK</code>). External network (<code>EXTERNAL_NETWORK</code>) connections are not supported.</p>"""
NetworkOrigin: TypeAlias = Literal[
    "AWS_NETWORK",
    "EXTERNAL_NETWORK",
]


# --- restJson1 ser/de ---
def _serialize_json(value: NetworkOrigin) -> str:
    return value
