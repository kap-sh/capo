"""Generated from Smithy shape ``com.amazonaws.licensemanager#EntitlementList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager.types.entitlement

EntitlementList: TypeAlias = list["capo_license_manager.types.entitlement.Entitlement"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EntitlementList) -> list:
    import capo_license_manager.types.entitlement

    out: list = []
    for item in value:
        out.append(capo_license_manager.types.entitlement._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> EntitlementList:
    import capo_license_manager.types.entitlement

    out: EntitlementList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_license_manager.types.entitlement._deserialize_aws_json_1_1(item)
        )
    return out
