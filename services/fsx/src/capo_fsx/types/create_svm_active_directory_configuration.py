"""Generated from Smithy shape ``com.amazonaws.fsx#CreateSvmActiveDirectoryConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.net_bios_alias
    import capo_fsx.types.self_managed_active_directory_configuration


class CreateSvmActiveDirectoryConfiguration(TypedDict, closed=True):
    net_bios_name: NotRequired["capo_fsx.types.net_bios_alias.NetBiosAlias"]
    """<p>The NetBIOS name of the Active Directory computer object that will be created for your SVM.</p>"""
    self_managed_active_directory_configuration: NotRequired[
        "capo_fsx.types.self_managed_active_directory_configuration.SelfManagedActiveDirectoryConfiguration"
    ]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateSvmActiveDirectoryConfiguration) -> dict:
    out: dict = {}
    if "net_bios_name" in value:
        out["NetBiosName"] = value["net_bios_name"]
    if "self_managed_active_directory_configuration" in value:
        import capo_fsx.types.self_managed_active_directory_configuration

        out["SelfManagedActiveDirectoryConfiguration"] = (
            capo_fsx.types.self_managed_active_directory_configuration._serialize_aws_json_1_1(
                value["self_managed_active_directory_configuration"]
            )
        )
    return out


def _redact_sensitive(value: CreateSvmActiveDirectoryConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "self_managed_active_directory_configuration" in value:
        import capo_fsx.types.self_managed_active_directory_configuration

        out["self_managed_active_directory_configuration"] = (
            capo_fsx.types.self_managed_active_directory_configuration._redact_sensitive(
                value["self_managed_active_directory_configuration"]
            )
        )
    return out
