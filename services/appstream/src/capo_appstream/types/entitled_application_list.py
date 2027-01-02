"""Generated from Smithy shape ``com.amazonaws.appstream#EntitledApplicationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appstream.types.entitled_application

EntitledApplicationList: TypeAlias = list[
    "capo_appstream.types.entitled_application.EntitledApplication"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EntitledApplicationList:
    import capo_appstream.types.entitled_application

    out: EntitledApplicationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appstream.types.entitled_application._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> EntitledApplicationList:
    import capo_appstream.types.entitled_application

    out: EntitledApplicationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appstream.types.entitled_application._deserialize_cbor(item))
    return out
