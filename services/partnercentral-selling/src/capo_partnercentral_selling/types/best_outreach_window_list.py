"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#BestOutreachWindowList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.best_outreach_window

BestOutreachWindowList: TypeAlias = list[
    "capo_partnercentral_selling.types.best_outreach_window.BestOutreachWindow"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: BestOutreachWindowList) -> list:
    import capo_partnercentral_selling.types.best_outreach_window

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_selling.types.best_outreach_window._serialize_aws_json_1_0(
                item
            )
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> BestOutreachWindowList:
    import capo_partnercentral_selling.types.best_outreach_window

    out: BestOutreachWindowList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_selling.types.best_outreach_window._deserialize_aws_json_1_0(
                item
            )
        )
    return out
