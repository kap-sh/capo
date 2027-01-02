"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#PropagatedHeadersEncoding``."""

from typing import Literal, TypeAlias, cast

"""<p>Specifies how the gateway encodes propagated headers and query parameters in the Lambda context object.</p>"""
PropagatedHeadersEncoding: TypeAlias = Literal[
    "JSON_NESTED",
    "JSON_STRING",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PropagatedHeadersEncoding) -> str:
    return value


def _deserialize_json(data: str) -> PropagatedHeadersEncoding:
    return cast(PropagatedHeadersEncoding, data)
