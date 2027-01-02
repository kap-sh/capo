"""Generated from Smithy shape ``com.amazonaws.ssm#AssociationDescriptionList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.association_description

AssociationDescriptionList: TypeAlias = list[
    "capo_ssm.types.association_description.AssociationDescription"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AssociationDescriptionList:
    import capo_ssm.types.association_description

    out: AssociationDescriptionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm.types.association_description._deserialize_aws_json_1_1(item)
        )
    return out


def _redact_sensitive(value: AssociationDescriptionList) -> list[Any]:
    import capo_ssm.types.association_description

    return [
        capo_ssm.types.association_description._redact_sensitive(item) for item in value
    ]
