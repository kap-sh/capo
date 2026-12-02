"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#PrincipalOutputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_redshift_serverless.types.principal_output

PrincipalOutputList: TypeAlias = list[
    "capo_redshift_serverless.types.principal_output.PrincipalOutput"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: PrincipalOutputList) -> list:
    import capo_redshift_serverless.types.principal_output

    out: list = []
    for item in value:
        out.append(
            capo_redshift_serverless.types.principal_output.serialize_aws_json_1_1(item)
        )
    return out


def deserialize_aws_json_1_1(data: list) -> PrincipalOutputList:
    import capo_redshift_serverless.types.principal_output

    out: PrincipalOutputList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_redshift_serverless.types.principal_output.deserialize_aws_json_1_1(
                item
            )
        )
    return out
