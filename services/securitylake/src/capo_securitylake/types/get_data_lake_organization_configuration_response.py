"""Generated from Smithy shape ``com.amazonaws.securitylake#GetDataLakeOrganizationConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securitylake.types.data_lake_auto_enable_new_account_configuration_list


class GetDataLakeOrganizationConfigurationResponse(TypedDict, closed=True):
    auto_enable_new_account: NotRequired[
        "capo_securitylake.types.data_lake_auto_enable_new_account_configuration_list.DataLakeAutoEnableNewAccountConfigurationList"
    ]
    """<p>The configuration used for new accounts in Security Lake.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDataLakeOrganizationConfigurationResponse:
    out: GetDataLakeOrganizationConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("autoEnableNewAccount") is not None:
        import capo_securitylake.types.data_lake_auto_enable_new_account_configuration_list

        out["auto_enable_new_account"] = (
            capo_securitylake.types.data_lake_auto_enable_new_account_configuration_list._deserialize_json(
                data["autoEnableNewAccount"]
            )
        )
    return out
