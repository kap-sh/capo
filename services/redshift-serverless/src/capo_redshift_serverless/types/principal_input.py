"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#PrincipalInput``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_redshift_serverless.errors import SerializationError
from capo_redshift_serverless.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_redshift_serverless.types.iam_principal_input


class PrincipalInputIamMember(TypedDict, closed=True):
    iam: "capo_redshift_serverless.types.iam_principal_input.IamPrincipalInput"


PrincipalInput: TypeAlias = PrincipalInputIamMember | UnknownUnionMember


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PrincipalInput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"PrincipalInput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "iam" in value:
        import capo_redshift_serverless.types.iam_principal_input

        return {
            "iam": capo_redshift_serverless.types.iam_principal_input._serialize_aws_json_1_1(
                value["iam"]
            )
        }
    else:
        raise SerializationError("PrincipalInput: no variant present")
