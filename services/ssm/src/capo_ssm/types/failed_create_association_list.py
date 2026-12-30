"""Generated from Smithy shape ``com.amazonaws.ssm#FailedCreateAssociationList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.failed_create_association

FailedCreateAssociationList: TypeAlias = list[
    "capo_ssm.types.failed_create_association.FailedCreateAssociation"
]


# --- awsJson1_1 ser/de ---
def deserialize_aws_json_1_1(data: list) -> FailedCreateAssociationList:
    import capo_ssm.types.failed_create_association

    out: FailedCreateAssociationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm.types.failed_create_association.deserialize_aws_json_1_1(item)
        )
    return out


def redact_sensitive(value: FailedCreateAssociationList) -> list[Any]:
    import capo_ssm.types.failed_create_association

    return [
        capo_ssm.types.failed_create_association.redact_sensitive(item)
        for item in value
    ]
