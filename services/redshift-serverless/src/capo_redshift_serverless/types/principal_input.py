"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#PrincipalInput``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_redshift_serverless.errors import DeserializationError, SerializationError
from capo_redshift_serverless.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_redshift_serverless.types.iam_principal_input


class PrincipalInputIamMember(TypedDict, closed=True):
    iam: "capo_redshift_serverless.types.iam_principal_input.IamPrincipalInput"


PrincipalInput: TypeAlias = PrincipalInputIamMember | UnknownUnionMember


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: PrincipalInput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"PrincipalInput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "iam" in value:
        import capo_redshift_serverless.types.iam_principal_input

        return {
            "iam": capo_redshift_serverless.types.iam_principal_input.serialize_aws_json_1_1(
                value["iam"]
            )
        }
    else:
        raise SerializationError("PrincipalInput: no variant present")


def deserialize_aws_json_1_1(data: dict) -> PrincipalInput:
    if data.get("iam") is not None:
        import capo_redshift_serverless.types.iam_principal_input

        return {
            "iam": capo_redshift_serverless.types.iam_principal_input.deserialize_aws_json_1_1(
                data["iam"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("PrincipalInput: no recognized variant key")
