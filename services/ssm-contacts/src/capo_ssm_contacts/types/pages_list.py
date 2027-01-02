"""Generated from Smithy shape ``com.amazonaws.ssmcontacts#PagesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_contacts.types.page

PagesList: TypeAlias = list["capo_ssm_contacts.types.page.Page"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PagesList:
    import capo_ssm_contacts.types.page

    out: PagesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm_contacts.types.page._deserialize_aws_json_1_1(item))
    return out
