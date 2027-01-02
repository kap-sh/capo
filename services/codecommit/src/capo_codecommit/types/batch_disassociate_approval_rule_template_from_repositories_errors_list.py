"""Generated from Smithy shape ``com.amazonaws.codecommit#BatchDisassociateApprovalRuleTemplateFromRepositoriesErrorsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.batch_disassociate_approval_rule_template_from_repositories_error

BatchDisassociateApprovalRuleTemplateFromRepositoriesErrorsList: TypeAlias = list[
    "capo_codecommit.types.batch_disassociate_approval_rule_template_from_repositories_error.BatchDisassociateApprovalRuleTemplateFromRepositoriesError"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: list,
) -> BatchDisassociateApprovalRuleTemplateFromRepositoriesErrorsList:
    import capo_codecommit.types.batch_disassociate_approval_rule_template_from_repositories_error

    out: BatchDisassociateApprovalRuleTemplateFromRepositoriesErrorsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codecommit.types.batch_disassociate_approval_rule_template_from_repositories_error._deserialize_aws_json_1_1(
                item
            )
        )
    return out
