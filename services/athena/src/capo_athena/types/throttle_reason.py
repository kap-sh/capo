"""Generated from Smithy shape ``com.amazonaws.athena#ThrottleReason``."""

from typing import Literal, TypeAlias, cast

"""<p>The reason for the query throttling, for example, when it exceeds the concurrent query limit.</p>"""
ThrottleReason: TypeAlias = Literal["CONCURRENT_QUERY_LIMIT_EXCEEDED",]


# --- restJson1 ser/de ---
def serialize_json(value: ThrottleReason) -> str:
    return value


def deserialize_json(data: str) -> ThrottleReason:
    return cast(ThrottleReason, data)
