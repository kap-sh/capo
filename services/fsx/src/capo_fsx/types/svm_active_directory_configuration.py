"""Generated from Smithy shape ``com.amazonaws.fsx#SvmActiveDirectoryConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.net_bios_alias
    import capo_fsx.types.self_managed_active_directory_attributes


class SvmActiveDirectoryConfiguration(TypedDict, closed=True):
    net_bios_name: NotRequired["capo_fsx.types.net_bios_alias.NetBiosAlias"]
    """<p>The NetBIOS name of the AD computer object to which the SVM is joined.</p>"""
    self_managed_active_directory_configuration: NotRequired[
        "capo_fsx.types.self_managed_active_directory_attributes.SelfManagedActiveDirectoryAttributes"
    ]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SvmActiveDirectoryConfiguration:
    out: SvmActiveDirectoryConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("NetBiosName") is not None:
        out["net_bios_name"] = data["NetBiosName"]
    if data.get("SelfManagedActiveDirectoryConfiguration") is not None:
        import capo_fsx.types.self_managed_active_directory_attributes

        out["self_managed_active_directory_configuration"] = (
            capo_fsx.types.self_managed_active_directory_attributes._deserialize_aws_json_1_1(
                data["SelfManagedActiveDirectoryConfiguration"]
            )
        )
    return out
