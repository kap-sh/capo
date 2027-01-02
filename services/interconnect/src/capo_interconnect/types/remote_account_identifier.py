"""Generated from Smithy shape ``com.amazonaws.interconnect#RemoteAccountIdentifier``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_interconnect.errors import SerializationError
from capo_interconnect.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_interconnect.types.remote_owner_account


class RemoteAccountIdentifierIdentifierMember(TypedDict, closed=True):
    identifier: "capo_interconnect.types.remote_owner_account.RemoteOwnerAccount"


RemoteAccountIdentifier: TypeAlias = (
    RemoteAccountIdentifierIdentifierMember | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RemoteAccountIdentifier) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"RemoteAccountIdentifier: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "identifier" in value:
        return {"identifier": value["identifier"]}
    else:
        raise SerializationError("RemoteAccountIdentifier: no variant present")


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RemoteAccountIdentifier) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"RemoteAccountIdentifier: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "identifier" in value:
        return {"identifier": value["identifier"]}
    else:
        raise SerializationError("RemoteAccountIdentifier: no variant present")
