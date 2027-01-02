"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsOrganizationScopeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_organization_scope

AwsOrganizationScopeList: TypeAlias = list[
    "capo_securityhub.types.aws_organization_scope.AwsOrganizationScope"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsOrganizationScopeList) -> list:
    import capo_securityhub.types.aws_organization_scope

    out: list = []
    for item in value:
        out.append(capo_securityhub.types.aws_organization_scope._serialize_json(item))
    return out


def _deserialize_json(data: list) -> AwsOrganizationScopeList:
    import capo_securityhub.types.aws_organization_scope

    out: AwsOrganizationScopeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_organization_scope._deserialize_json(item)
        )
    return out
