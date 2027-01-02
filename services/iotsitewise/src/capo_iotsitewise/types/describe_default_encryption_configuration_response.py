"""Generated from Smithy shape ``com.amazonaws.iotsitewise#DescribeDefaultEncryptionConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iotsitewise.errors import DeserializationError

if TYPE_CHECKING:
    import capo_iotsitewise.types.arn
    import capo_iotsitewise.types.configuration_status
    import capo_iotsitewise.types.encryption_type


class DescribeDefaultEncryptionConfigurationResponse(TypedDict, closed=True):
    encryption_type: "capo_iotsitewise.types.encryption_type.EncryptionType"
    """<p>The type of encryption used for the encryption configuration.</p>"""
    kms_key_arn: NotRequired["capo_iotsitewise.types.arn.ARN"]
    """<p>The key ARN of the customer managed key used for KMS encryption if you use <code>KMS_BASED_ENCRYPTION</code>.</p>"""
    configuration_status: (
        "capo_iotsitewise.types.configuration_status.ConfigurationStatus"
    )
    """<p>The status of the account configuration. This contains the <code>ConfigurationState</code>. If there's an error, it also contains the <code>ErrorDetails</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeDefaultEncryptionConfigurationResponse:
    out: DescribeDefaultEncryptionConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("encryptionType") is not None:
        import capo_iotsitewise.types.encryption_type

        out["encryption_type"] = (
            capo_iotsitewise.types.encryption_type._deserialize_json(
                data["encryptionType"]
            )
        )
    else:
        import typing

        out["encryption_type"] = typing.cast(
            "capo_iotsitewise.types.encryption_type.EncryptionType", ""
        )
    if data.get("kmsKeyArn") is not None:
        out["kms_key_arn"] = data["kmsKeyArn"]
    if data.get("configurationStatus") is not None:
        import capo_iotsitewise.types.configuration_status

        out["configuration_status"] = (
            capo_iotsitewise.types.configuration_status._deserialize_json(
                data["configurationStatus"]
            )
        )
    else:
        raise DeserializationError(
            "DescribeDefaultEncryptionConfigurationResponse.configuration_status required"
        )
    return out
