"""Generated from Smithy shape ``com.amazonaws.kafka#UserIdentity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string
    import capo_kafka.types.user_identity_type


class UserIdentity(TypedDict, closed=True):
    type: NotRequired["capo_kafka.types.user_identity_type.UserIdentityType"]
    """<p>The identity type of the requester that calls the API operation.</p>"""
    principal_id: NotRequired["capo_kafka.types.__string.__string"]
    """<p>A unique identifier for the requester that calls the API operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UserIdentity:
    out: UserIdentity = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        import capo_kafka.types.user_identity_type

        out["type"] = capo_kafka.types.user_identity_type._deserialize_json(
            data["type"]
        )
    if data.get("principalId") is not None:
        out["principal_id"] = data["principalId"]
    return out
