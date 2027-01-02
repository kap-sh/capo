"""Generated from Smithy shape ``com.amazonaws.licensemanager#EntitlementDataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager.types.entitlement_data

EntitlementDataList: TypeAlias = list[
    "capo_license_manager.types.entitlement_data.EntitlementData"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EntitlementDataList) -> list:
    import capo_license_manager.types.entitlement_data

    out: list = []
    for item in value:
        out.append(
            capo_license_manager.types.entitlement_data._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> EntitlementDataList:
    import capo_license_manager.types.entitlement_data

    out: EntitlementDataList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_license_manager.types.entitlement_data._deserialize_aws_json_1_1(item)
        )
    return out
