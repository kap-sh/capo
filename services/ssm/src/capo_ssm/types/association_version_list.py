"""Generated from Smithy shape ``com.amazonaws.ssm#AssociationVersionList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.association_version_info

AssociationVersionList: TypeAlias = list[
    "capo_ssm.types.association_version_info.AssociationVersionInfo"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AssociationVersionList:
    import capo_ssm.types.association_version_info

    out: AssociationVersionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm.types.association_version_info._deserialize_aws_json_1_1(item)
        )
    return out


def _redact_sensitive(value: AssociationVersionList) -> list[Any]:
    import capo_ssm.types.association_version_info

    return [
        capo_ssm.types.association_version_info._redact_sensitive(item)
        for item in value
    ]
