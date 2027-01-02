"""Generated from Smithy shape ``com.amazonaws.codedeploy#ApplicationsInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codedeploy.types.application_info

ApplicationsInfoList: TypeAlias = list[
    "capo_codedeploy.types.application_info.ApplicationInfo"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ApplicationsInfoList:
    import capo_codedeploy.types.application_info

    out: ApplicationsInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codedeploy.types.application_info._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ApplicationsInfoList:
    import capo_codedeploy.types.application_info

    out: ApplicationsInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codedeploy.types.application_info._deserialize_cbor(item))
    return out
