"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsAmazonMqBrokerUsersList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_amazon_mq_broker_users_details

AwsAmazonMqBrokerUsersList: TypeAlias = list[
    "capo_securityhub.types.aws_amazon_mq_broker_users_details.AwsAmazonMqBrokerUsersDetails"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsAmazonMqBrokerUsersList) -> list:
    import capo_securityhub.types.aws_amazon_mq_broker_users_details

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_amazon_mq_broker_users_details._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AwsAmazonMqBrokerUsersList:
    import capo_securityhub.types.aws_amazon_mq_broker_users_details

    out: AwsAmazonMqBrokerUsersList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_amazon_mq_broker_users_details._deserialize_json(
                item
            )
        )
    return out
