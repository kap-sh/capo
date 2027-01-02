"""Generated from Smithy shape ``com.amazonaws.partnercentralbenefits#FileDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_benefits.types.file_detail

FileDetails: TypeAlias = list[
    "capo_partnercentral_benefits.types.file_detail.FileDetail"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> FileDetails:
    import capo_partnercentral_benefits.types.file_detail

    out: FileDetails = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_benefits.types.file_detail._deserialize_aws_json_1_0(
                item
            )
        )
    return out
