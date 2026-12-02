"""Generated from Smithy shape ``com.amazonaws.s3files#NetworkOrigin``."""

from typing import Literal, TypeAlias, cast

"""<p>Indicates whether the client connects to the file system from within the Amazon Web Services Cloud (<code>AWS_NETWORK</code>). External network (<code>EXTERNAL_NETWORK</code>) connections are not supported.</p>"""
NetworkOrigin: TypeAlias = Literal[
    "AWS_NETWORK",
    "EXTERNAL_NETWORK",
]


# --- restJson1 ser/de ---
def serialize_json(value: NetworkOrigin) -> str:
    return value


def deserialize_json(data: str) -> NetworkOrigin:
    return cast(NetworkOrigin, data)
