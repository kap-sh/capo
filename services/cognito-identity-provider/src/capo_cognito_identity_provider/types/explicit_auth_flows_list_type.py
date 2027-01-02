"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#ExplicitAuthFlowsListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.explicit_auth_flows_type

ExplicitAuthFlowsListType: TypeAlias = list[
    "capo_cognito_identity_provider.types.explicit_auth_flows_type.ExplicitAuthFlowsType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ExplicitAuthFlowsListType) -> list:
    import capo_cognito_identity_provider.types.explicit_auth_flows_type

    out: list = []
    for item in value:
        out.append(
            capo_cognito_identity_provider.types.explicit_auth_flows_type._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> ExplicitAuthFlowsListType:
    import capo_cognito_identity_provider.types.explicit_auth_flows_type

    out: ExplicitAuthFlowsListType = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cognito_identity_provider.types.explicit_auth_flows_type._deserialize_aws_json_1_1(
                item
            )
        )
    return out
