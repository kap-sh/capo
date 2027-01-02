"""Generated from Smithy shape ``com.amazonaws.directoryservice#DescribeLDAPSSettingsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.ldaps_settings_info
    import capo_directory_service.types.next_token


class DescribeLDAPSSettingsResult(TypedDict, closed=True):
    ldaps_settings_info: NotRequired[
        "capo_directory_service.types.ldaps_settings_info.LDAPSSettingsInfo"
    ]
    """<p>Information about LDAP security for the specified directory, including status of enablement, state last updated date time, and the reason for the state.</p>"""
    next_token: NotRequired["capo_directory_service.types.next_token.NextToken"]
    """<p>The next token used to retrieve the LDAPS settings if the number of setting types exceeds page limit and there is another page.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeLDAPSSettingsResult:
    out: DescribeLDAPSSettingsResult = {}  # type: ignore[typeddict-item]
    if data.get("LDAPSSettingsInfo") is not None:
        import capo_directory_service.types.ldaps_settings_info

        out["ldaps_settings_info"] = (
            capo_directory_service.types.ldaps_settings_info._deserialize_aws_json_1_1(
                data["LDAPSSettingsInfo"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeLDAPSSettingsResult:
    out: DescribeLDAPSSettingsResult = {}  # type: ignore[typeddict-item]
    if data.get("LDAPSSettingsInfo") is not None:
        import capo_directory_service.types.ldaps_settings_info

        out["ldaps_settings_info"] = (
            capo_directory_service.types.ldaps_settings_info._deserialize_cbor(
                data["LDAPSSettingsInfo"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
