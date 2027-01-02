"""Generated from Smithy shape ``com.amazonaws.evs#LicenseInfoList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_evs.types.license_info

LicenseInfoList: TypeAlias = list["capo_evs.types.license_info.LicenseInfo"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: LicenseInfoList) -> list:
    import capo_evs.types.license_info

    out: list = []
    for item in value:
        out.append(capo_evs.types.license_info._serialize_aws_json_1_0(item))
    return out


def _deserialize_aws_json_1_0(data: list) -> LicenseInfoList:
    import capo_evs.types.license_info

    out: LicenseInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_evs.types.license_info._deserialize_aws_json_1_0(item))
    return out


def _redact_sensitive(value: LicenseInfoList) -> list[Any]:
    import capo_evs.types.license_info

    return [capo_evs.types.license_info._redact_sensitive(item) for item in value]
