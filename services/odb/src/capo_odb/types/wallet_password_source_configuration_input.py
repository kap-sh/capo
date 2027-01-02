"""Generated from Smithy shape ``com.amazonaws.odb#WalletPasswordSourceConfigurationInput``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_odb.errors import SerializationError
from capo_odb.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_odb.types.customer_managed_aws_secret_configuration_input


class WalletPasswordSourceConfigurationInputCustomerManagedAwsSecretMember(
    TypedDict, closed=True
):
    customerManagedAwsSecret: "capo_odb.types.customer_managed_aws_secret_configuration_input.CustomerManagedAwsSecretConfigurationInput"


WalletPasswordSourceConfigurationInput: TypeAlias = (
    WalletPasswordSourceConfigurationInputCustomerManagedAwsSecretMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: WalletPasswordSourceConfigurationInput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"WalletPasswordSourceConfigurationInput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "customerManagedAwsSecret" in value:
        import capo_odb.types.customer_managed_aws_secret_configuration_input

        return {
            "customerManagedAwsSecret": capo_odb.types.customer_managed_aws_secret_configuration_input._serialize_aws_json_1_0(
                value["customerManagedAwsSecret"]
            )
        }
    else:
        raise SerializationError(
            "WalletPasswordSourceConfigurationInput: no variant present"
        )
