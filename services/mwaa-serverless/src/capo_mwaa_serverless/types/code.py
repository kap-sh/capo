"""Generated from Smithy shape ``com.amazonaws.mwaaserverless#Code``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_mwaa_serverless.errors import DeserializationError, SerializationError
from capo_mwaa_serverless.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_mwaa_serverless.types.s3_location


class CodeS3LocationMember(TypedDict, closed=True):
    S3Location: "capo_mwaa_serverless.types.s3_location.S3Location"


Code: TypeAlias = CodeS3LocationMember | UnknownUnionMember


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Code) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"Code: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "S3Location" in value:
        import capo_mwaa_serverless.types.s3_location

        return {
            "S3Location": capo_mwaa_serverless.types.s3_location._serialize_aws_json_1_0(
                value["S3Location"]
            )
        }
    else:
        raise SerializationError("Code: no variant present")


def _deserialize_aws_json_1_0(data: dict) -> Code:
    if data.get("S3Location") is not None:
        import capo_mwaa_serverless.types.s3_location

        return {
            "S3Location": capo_mwaa_serverless.types.s3_location._deserialize_aws_json_1_0(
                data["S3Location"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("Code: no recognized variant key")
