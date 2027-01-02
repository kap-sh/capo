"""Generated from Smithy shape ``com.amazonaws.assurance#CommentFilterName``."""

from typing import Literal, TypeAlias

"""<p>An attribute of a comment that <code>ListComments</code> can filter on. The only supported value is <code>task-id</code>.</p>"""
CommentFilterName: TypeAlias = Literal["task-id",]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CommentFilterName) -> str:
    return value
