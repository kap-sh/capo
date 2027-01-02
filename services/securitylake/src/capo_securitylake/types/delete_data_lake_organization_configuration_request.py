"""Generated from Smithy shape ``com.amazonaws.securitylake#DeleteDataLakeOrganizationConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securitylake.types.data_lake_auto_enable_new_account_configuration_list


class DeleteDataLakeOrganizationConfigurationRequest(TypedDict, closed=True):
    auto_enable_new_account: NotRequired[
        "capo_securitylake.types.data_lake_auto_enable_new_account_configuration_list.DataLakeAutoEnableNewAccountConfigurationList"
    ]
    """<p>Turns off automatic enablement of Security Lake for member accounts that are added to an organization.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteDataLakeOrganizationConfigurationRequest) -> dict:
    out: dict = {}
    if "auto_enable_new_account" in value:
        import capo_securitylake.types.data_lake_auto_enable_new_account_configuration_list

        out["autoEnableNewAccount"] = (
            capo_securitylake.types.data_lake_auto_enable_new_account_configuration_list._serialize_json(
                value["auto_enable_new_account"]
            )
        )
    return out
