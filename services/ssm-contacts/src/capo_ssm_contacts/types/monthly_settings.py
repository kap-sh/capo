"""Generated from Smithy shape ``com.amazonaws.ssmcontacts#MonthlySettings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_contacts.types.monthly_setting

MonthlySettings: TypeAlias = list[
    "capo_ssm_contacts.types.monthly_setting.MonthlySetting"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MonthlySettings) -> list:
    import capo_ssm_contacts.types.monthly_setting

    out: list = []
    for item in value:
        out.append(
            capo_ssm_contacts.types.monthly_setting._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> MonthlySettings:
    import capo_ssm_contacts.types.monthly_setting

    out: MonthlySettings = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm_contacts.types.monthly_setting._deserialize_aws_json_1_1(item)
        )
    return out
