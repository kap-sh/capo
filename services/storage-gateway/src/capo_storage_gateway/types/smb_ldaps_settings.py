"""Generated from Smithy shape ``com.amazonaws.storagegateway#SMBLdapsSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.ldap_transport
    import capo_storage_gateway.types.smb_ldaps_certificate_info_list


class SMBLdapsSettings(TypedDict, closed=True):
    transport: NotRequired["capo_storage_gateway.types.ldap_transport.LdapTransport"]
    """<p>The transport set by your last successful <code>UpdateSMBLdapsSettings</code> call: <code>LDAP</code> or <code>LDAPS</code>. It's <code>LDAP</code> if you have never set the transport.</p>"""
    certificates: NotRequired[
        "capo_storage_gateway.types.smb_ldaps_certificate_info_list.SMBLdapsCertificateInfoList"
    ]
    """<p>One entry for each certificate in the bundle that the gateway stores. This field is absent if the gateway has no stored bundle, or if <code>DescribeSMBSettings</code> can't reach the gateway. The certificate contents are never returned.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SMBLdapsSettings:
    out: SMBLdapsSettings = {}  # type: ignore[typeddict-item]
    if data.get("Transport") is not None:
        import capo_storage_gateway.types.ldap_transport

        out["transport"] = (
            capo_storage_gateway.types.ldap_transport._deserialize_aws_json_1_1(
                data["Transport"]
            )
        )
    if data.get("Certificates") is not None:
        import capo_storage_gateway.types.smb_ldaps_certificate_info_list

        out["certificates"] = (
            capo_storage_gateway.types.smb_ldaps_certificate_info_list._deserialize_aws_json_1_1(
                data["Certificates"]
            )
        )
    return out
