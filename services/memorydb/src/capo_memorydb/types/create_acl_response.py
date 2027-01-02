"""Generated from Smithy shape ``com.amazonaws.memorydb#CreateACLResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_memorydb.types.acl


class CreateACLResponse(TypedDict, closed=True):
    acl: NotRequired["capo_memorydb.types.acl.ACL"]
    """<p>The newly-created Access Control List.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateACLResponse:
    out: CreateACLResponse = {}  # type: ignore[typeddict-item]
    if data.get("ACL") is not None:
        import capo_memorydb.types.acl

        out["acl"] = capo_memorydb.types.acl._deserialize_aws_json_1_1(data["ACL"])
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> CreateACLResponse:
    out: CreateACLResponse = {}  # type: ignore[typeddict-item]
    if data.get("ACL") is not None:
        import capo_memorydb.types.acl

        out["acl"] = capo_memorydb.types.acl._deserialize_cbor(data["ACL"])
    return out
