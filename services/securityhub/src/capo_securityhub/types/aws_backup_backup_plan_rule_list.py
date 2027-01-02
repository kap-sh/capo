"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsBackupBackupPlanRuleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_backup_backup_plan_rule_details

AwsBackupBackupPlanRuleList: TypeAlias = list[
    "capo_securityhub.types.aws_backup_backup_plan_rule_details.AwsBackupBackupPlanRuleDetails"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsBackupBackupPlanRuleList) -> list:
    import capo_securityhub.types.aws_backup_backup_plan_rule_details

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_backup_backup_plan_rule_details._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AwsBackupBackupPlanRuleList:
    import capo_securityhub.types.aws_backup_backup_plan_rule_details

    out: AwsBackupBackupPlanRuleList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_backup_backup_plan_rule_details._deserialize_json(
                item
            )
        )
    return out
