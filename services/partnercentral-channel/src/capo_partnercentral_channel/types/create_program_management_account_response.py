"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#CreateProgramManagementAccountResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.create_program_management_account_detail


class CreateProgramManagementAccountResponse(TypedDict, closed=True):
    program_management_account_detail: NotRequired[
        "capo_partnercentral_channel.types.create_program_management_account_detail.CreateProgramManagementAccountDetail"
    ]
    """<p>Details of the created program management account.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CreateProgramManagementAccountResponse:
    out: CreateProgramManagementAccountResponse = {}  # type: ignore[typeddict-item]
    if data.get("programManagementAccountDetail") is not None:
        import capo_partnercentral_channel.types.create_program_management_account_detail

        out["program_management_account_detail"] = (
            capo_partnercentral_channel.types.create_program_management_account_detail._deserialize_aws_json_1_0(
                data["programManagementAccountDetail"]
            )
        )
    return out
