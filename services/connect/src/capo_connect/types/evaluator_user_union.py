"""Generated from Smithy shape ``com.amazonaws.connect#EvaluatorUserUnion``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_connect.errors import SerializationError
from capo_connect.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_connect.types.arn


class EvaluatorUserUnionConnectUserArnMember(TypedDict, closed=True):
    ConnectUserArn: "capo_connect.types.arn.ARN"


EvaluatorUserUnion: TypeAlias = (
    EvaluatorUserUnionConnectUserArnMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: EvaluatorUserUnion) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"EvaluatorUserUnion: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "ConnectUserArn" in value:
        return {"ConnectUserArn": value["ConnectUserArn"]}
    else:
        raise SerializationError("EvaluatorUserUnion: no variant present")
