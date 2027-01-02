"""Generated from Smithy shape ``com.amazonaws.applicationinsights#ApplicationInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_insights.types.application_info

ApplicationInfoList: TypeAlias = list[
    "capo_application_insights.types.application_info.ApplicationInfo"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ApplicationInfoList:
    import capo_application_insights.types.application_info

    out: ApplicationInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_insights.types.application_info._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ApplicationInfoList:
    import capo_application_insights.types.application_info

    out: ApplicationInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_insights.types.application_info._deserialize_cbor(item)
        )
    return out
