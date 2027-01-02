"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#ErrorDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_account.types.error_detail

ErrorDetailList: TypeAlias = list[
    "capo_partnercentral_account.types.error_detail.ErrorDetail"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ErrorDetailList:
    import capo_partnercentral_account.types.error_detail

    out: ErrorDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_account.types.error_detail._deserialize_aws_json_1_0(
                item
            )
        )
    return out
