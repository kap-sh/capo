"""Generated from Smithy shape ``com.amazonaws.licensemanager#TokenList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager.types.token_data

TokenList: TypeAlias = list["capo_license_manager.types.token_data.TokenData"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TokenList:
    import capo_license_manager.types.token_data

    out: TokenList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_license_manager.types.token_data._deserialize_aws_json_1_1(item)
        )
    return out
