"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#PrincipalOutput``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_redshift_serverless.errors import DeserializationError
from capo_redshift_serverless.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_redshift_serverless.types.iam_principal_output


class PrincipalOutputIamMember(TypedDict, closed=True):
    iam: "capo_redshift_serverless.types.iam_principal_output.IamPrincipalOutput"


PrincipalOutput: TypeAlias = PrincipalOutputIamMember | UnknownUnionMember


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PrincipalOutput:
    if data.get("iam") is not None:
        import capo_redshift_serverless.types.iam_principal_output

        return {
            "iam": capo_redshift_serverless.types.iam_principal_output._deserialize_aws_json_1_1(
                data["iam"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("PrincipalOutput: no recognized variant key")
