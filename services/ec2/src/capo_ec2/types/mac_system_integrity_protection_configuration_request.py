"""Generated from Smithy shape ``com.amazonaws.ec2#MacSystemIntegrityProtectionConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.mac_system_integrity_protection_setting_status


class MacSystemIntegrityProtectionConfigurationRequest(TypedDict, closed=True):
    apple_internal: NotRequired[
        "capo_ec2.types.mac_system_integrity_protection_setting_status.MacSystemIntegrityProtectionSettingStatus"
    ]
    """<p>Enables or disables Apple Internal.</p>"""
    base_system: NotRequired[
        "capo_ec2.types.mac_system_integrity_protection_setting_status.MacSystemIntegrityProtectionSettingStatus"
    ]
    """<p>Enables or disables Base System.</p>"""
    debugging_restrictions: NotRequired[
        "capo_ec2.types.mac_system_integrity_protection_setting_status.MacSystemIntegrityProtectionSettingStatus"
    ]
    """<p>Enables or disables Debugging Restrictions.</p>"""
    d_trace_restrictions: NotRequired[
        "capo_ec2.types.mac_system_integrity_protection_setting_status.MacSystemIntegrityProtectionSettingStatus"
    ]
    """<p>Enables or disables Dtrace Restrictions.</p>"""
    filesystem_protections: NotRequired[
        "capo_ec2.types.mac_system_integrity_protection_setting_status.MacSystemIntegrityProtectionSettingStatus"
    ]
    """<p>Enables or disables Filesystem Protections.</p>"""
    kext_signing: NotRequired[
        "capo_ec2.types.mac_system_integrity_protection_setting_status.MacSystemIntegrityProtectionSettingStatus"
    ]
    """<p>Enables or disables Kext Signing.</p>"""
    nvram_protections: NotRequired[
        "capo_ec2.types.mac_system_integrity_protection_setting_status.MacSystemIntegrityProtectionSettingStatus"
    ]
    """<p>Enables or disables Nvram Protections.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: MacSystemIntegrityProtectionConfigurationRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "apple_internal" in value:
        import capo_ec2.types.mac_system_integrity_protection_setting_status

        capo_ec2.types.mac_system_integrity_protection_setting_status._serialize_ec2_query(
            value["apple_internal"], pairs, f"{key_prefix}AppleInternal"
        )
    if "base_system" in value:
        import capo_ec2.types.mac_system_integrity_protection_setting_status

        capo_ec2.types.mac_system_integrity_protection_setting_status._serialize_ec2_query(
            value["base_system"], pairs, f"{key_prefix}BaseSystem"
        )
    if "debugging_restrictions" in value:
        import capo_ec2.types.mac_system_integrity_protection_setting_status

        capo_ec2.types.mac_system_integrity_protection_setting_status._serialize_ec2_query(
            value["debugging_restrictions"], pairs, f"{key_prefix}DebuggingRestrictions"
        )
    if "d_trace_restrictions" in value:
        import capo_ec2.types.mac_system_integrity_protection_setting_status

        capo_ec2.types.mac_system_integrity_protection_setting_status._serialize_ec2_query(
            value["d_trace_restrictions"], pairs, f"{key_prefix}DTraceRestrictions"
        )
    if "filesystem_protections" in value:
        import capo_ec2.types.mac_system_integrity_protection_setting_status

        capo_ec2.types.mac_system_integrity_protection_setting_status._serialize_ec2_query(
            value["filesystem_protections"], pairs, f"{key_prefix}FilesystemProtections"
        )
    if "kext_signing" in value:
        import capo_ec2.types.mac_system_integrity_protection_setting_status

        capo_ec2.types.mac_system_integrity_protection_setting_status._serialize_ec2_query(
            value["kext_signing"], pairs, f"{key_prefix}KextSigning"
        )
    if "nvram_protections" in value:
        import capo_ec2.types.mac_system_integrity_protection_setting_status

        capo_ec2.types.mac_system_integrity_protection_setting_status._serialize_ec2_query(
            value["nvram_protections"], pairs, f"{key_prefix}NvramProtections"
        )
