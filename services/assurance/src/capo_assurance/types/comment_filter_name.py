"""Generated from Smithy shape ``com.amazonaws.assurance#CommentFilterName``."""

from typing import Literal, TypeAlias, cast

"""<p>An attribute of a comment that <code>ListComments</code> can filter on. The only supported value is <code>task-id</code>.</p>"""
CommentFilterName: TypeAlias = Literal["task-id",]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CommentFilterName) -> str:
    return value


def deserialize_cbor(data: str) -> CommentFilterName:
    return cast(CommentFilterName, data)
