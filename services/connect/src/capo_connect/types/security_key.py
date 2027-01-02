"""Generated from Smithy shape ``com.amazonaws.connect#SecurityKey``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.association_id
    import capo_connect.types.pem
    import capo_connect.types.timestamp


class SecurityKey(TypedDict, closed=True):
    association_id: NotRequired["capo_connect.types.association_id.AssociationId"]
    """<p>The existing association identifier that uniquely identifies the resource type and storage config for the given instance ID.</p>"""
    key: NotRequired["capo_connect.types.pem.PEM"]
    """<p>The key of the security key.</p>"""
    creation_time: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>When the security key was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SecurityKey:
    out: SecurityKey = {}  # type: ignore[typeddict-item]
    if data.get("AssociationId") is not None:
        out["association_id"] = data["AssociationId"]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    if data.get("CreationTime") is not None:
        import capo_connect.types.timestamp

        out["creation_time"] = capo_connect.types.timestamp._deserialize_json(
            data["CreationTime"]
        )
    return out
