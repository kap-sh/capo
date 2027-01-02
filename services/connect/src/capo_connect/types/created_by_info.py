"""Generated from Smithy shape ``com.amazonaws.connect#CreatedByInfo``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_connect.errors import DeserializationError, SerializationError
from capo_connect.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_connect.types.arn


class CreatedByInfoConnectUserArnMember(TypedDict, closed=True):
    ConnectUserArn: "capo_connect.types.arn.ARN"


class CreatedByInfoAWSIdentityArnMember(TypedDict, closed=True):
    AWSIdentityArn: "capo_connect.types.arn.ARN"


CreatedByInfo: TypeAlias = (
    CreatedByInfoConnectUserArnMember
    | CreatedByInfoAWSIdentityArnMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: CreatedByInfo) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"CreatedByInfo: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "ConnectUserArn" in value:
        return {"ConnectUserArn": value["ConnectUserArn"]}
    elif "AWSIdentityArn" in value:
        return {"AWSIdentityArn": value["AWSIdentityArn"]}
    else:
        raise SerializationError("CreatedByInfo: no variant present")


def _deserialize_json(data: dict) -> CreatedByInfo:
    if data.get("ConnectUserArn") is not None:
        return {"ConnectUserArn": data["ConnectUserArn"]}
    elif data.get("AWSIdentityArn") is not None:
        return {"AWSIdentityArn": data["AWSIdentityArn"]}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("CreatedByInfo: no recognized variant key")
