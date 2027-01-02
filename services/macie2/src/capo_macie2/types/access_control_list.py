"""Generated from Smithy shape ``com.amazonaws.macie2#AccessControlList``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__boolean


class AccessControlList(TypedDict, closed=True):
    allows_public_read_access: NotRequired["capo_macie2.types.__boolean.__boolean"]
    """<p>Specifies whether the ACL grants the general public with read access permissions for the bucket.</p>"""
    allows_public_write_access: NotRequired["capo_macie2.types.__boolean.__boolean"]
    """<p>Specifies whether the ACL grants the general public with write access permissions for the bucket.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AccessControlList:
    out: AccessControlList = {}  # type: ignore[typeddict-item]
    if data.get("allowsPublicReadAccess") is not None:
        out["allows_public_read_access"] = data["allowsPublicReadAccess"]
    if data.get("allowsPublicWriteAccess") is not None:
        out["allows_public_write_access"] = data["allowsPublicWriteAccess"]
    return out
