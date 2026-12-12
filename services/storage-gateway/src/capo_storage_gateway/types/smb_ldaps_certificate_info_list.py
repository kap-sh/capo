"""Generated from Smithy shape ``com.amazonaws.storagegateway#SMBLdapsCertificateInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_storage_gateway.types.smb_ldaps_certificate_info

SMBLdapsCertificateInfoList: TypeAlias = list[
    "capo_storage_gateway.types.smb_ldaps_certificate_info.SMBLdapsCertificateInfo"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SMBLdapsCertificateInfoList) -> list:
    import capo_storage_gateway.types.smb_ldaps_certificate_info

    out: list = []
    for item in value:
        out.append(
            capo_storage_gateway.types.smb_ldaps_certificate_info.serialize_aws_json_1_1(
                item
            )
        )
    return out


def deserialize_aws_json_1_1(data: list) -> SMBLdapsCertificateInfoList:
    import capo_storage_gateway.types.smb_ldaps_certificate_info

    out: SMBLdapsCertificateInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_storage_gateway.types.smb_ldaps_certificate_info.deserialize_aws_json_1_1(
                item
            )
        )
    return out
