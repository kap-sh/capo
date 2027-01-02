"""Generated from Smithy shape ``com.amazonaws.ssoadmin#ApplicationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sso_admin.types.application

ApplicationList: TypeAlias = list["capo_sso_admin.types.application.Application"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ApplicationList:
    import capo_sso_admin.types.application

    out: ApplicationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sso_admin.types.application._deserialize_aws_json_1_1(item))
    return out
