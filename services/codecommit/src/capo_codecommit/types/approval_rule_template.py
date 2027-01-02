"""Generated from Smithy shape ``com.amazonaws.codecommit#ApprovalRuleTemplate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.approval_rule_template_content
    import capo_codecommit.types.approval_rule_template_description
    import capo_codecommit.types.approval_rule_template_id
    import capo_codecommit.types.approval_rule_template_name
    import capo_codecommit.types.arn
    import capo_codecommit.types.creation_date
    import capo_codecommit.types.last_modified_date
    import capo_codecommit.types.rule_content_sha256


class ApprovalRuleTemplate(TypedDict, closed=True):
    approval_rule_template_id: NotRequired[
        "capo_codecommit.types.approval_rule_template_id.ApprovalRuleTemplateId"
    ]
    """<p>The system-generated ID of the approval rule template.</p>"""
    approval_rule_template_name: NotRequired[
        "capo_codecommit.types.approval_rule_template_name.ApprovalRuleTemplateName"
    ]
    """<p>The name of the approval rule template.</p>"""
    approval_rule_template_description: NotRequired[
        "capo_codecommit.types.approval_rule_template_description.ApprovalRuleTemplateDescription"
    ]
    """<p>The description of the approval rule template.</p>"""
    approval_rule_template_content: NotRequired[
        "capo_codecommit.types.approval_rule_template_content.ApprovalRuleTemplateContent"
    ]
    """<p>The content of the approval rule template.</p>"""
    rule_content_sha256: NotRequired[
        "capo_codecommit.types.rule_content_sha256.RuleContentSha256"
    ]
    """<p>The SHA-256 hash signature for the content of the approval rule template.</p>"""
    last_modified_date: NotRequired[
        "capo_codecommit.types.last_modified_date.LastModifiedDate"
    ]
    """<p>The date the approval rule template was most recently changed, in timestamp format.</p>"""
    creation_date: NotRequired["capo_codecommit.types.creation_date.CreationDate"]
    """<p>The date the approval rule template was created, in timestamp format.</p>"""
    last_modified_user: NotRequired["capo_codecommit.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the user who made the most recent changes to the approval rule template.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ApprovalRuleTemplate:
    out: ApprovalRuleTemplate = {}  # type: ignore[typeddict-item]
    if data.get("approvalRuleTemplateId") is not None:
        out["approval_rule_template_id"] = data["approvalRuleTemplateId"]
    if data.get("approvalRuleTemplateName") is not None:
        out["approval_rule_template_name"] = data["approvalRuleTemplateName"]
    if data.get("approvalRuleTemplateDescription") is not None:
        out["approval_rule_template_description"] = data[
            "approvalRuleTemplateDescription"
        ]
    if data.get("approvalRuleTemplateContent") is not None:
        out["approval_rule_template_content"] = data["approvalRuleTemplateContent"]
    if data.get("ruleContentSha256") is not None:
        out["rule_content_sha256"] = data["ruleContentSha256"]
    if data.get("lastModifiedDate") is not None:
        import capo_codecommit.types.last_modified_date

        out["last_modified_date"] = (
            capo_codecommit.types.last_modified_date._deserialize_aws_json_1_1(
                data["lastModifiedDate"]
            )
        )
    if data.get("creationDate") is not None:
        import capo_codecommit.types.creation_date

        out["creation_date"] = (
            capo_codecommit.types.creation_date._deserialize_aws_json_1_1(
                data["creationDate"]
            )
        )
    if data.get("lastModifiedUser") is not None:
        out["last_modified_user"] = data["lastModifiedUser"]
    return out
