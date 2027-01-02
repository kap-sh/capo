"""Generated from Smithy shape ``com.amazonaws.connectcases#GetCaseRuleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcases.types.case_rule_arn
    import capo_connectcases.types.case_rule_description
    import capo_connectcases.types.case_rule_details
    import capo_connectcases.types.case_rule_id
    import capo_connectcases.types.case_rule_name
    import capo_connectcases.types.created_time
    import capo_connectcases.types.deleted
    import capo_connectcases.types.last_modified_time
    import capo_connectcases.types.tags


class GetCaseRuleResponse(TypedDict, closed=True):
    case_rule_id: "capo_connectcases.types.case_rule_id.CaseRuleId"
    """<p>Unique identifier of a case rule.</p>"""
    name: "capo_connectcases.types.case_rule_name.CaseRuleName"
    """<p>Name of the case rule.</p>"""
    case_rule_arn: "capo_connectcases.types.case_rule_arn.CaseRuleArn"
    """<p>The Amazon Resource Name (ARN) of the case rule.</p>"""
    rule: "capo_connectcases.types.case_rule_details.CaseRuleDetails"
    """<p>Represents what rule type should take place, under what conditions.</p>"""
    description: NotRequired[
        "capo_connectcases.types.case_rule_description.CaseRuleDescription"
    ]
    """<p>Description of a case rule.</p>"""
    deleted: "capo_connectcases.types.deleted.Deleted"
    """<p>Indicates whether the resource has been deleted.</p>"""
    created_time: NotRequired["capo_connectcases.types.created_time.CreatedTime"]
    """<p>Timestamp when the resource was created.</p>"""
    last_modified_time: NotRequired[
        "capo_connectcases.types.last_modified_time.LastModifiedTime"
    ]
    """<p>Timestamp when the resource was created or last modified.</p>"""
    tags: NotRequired["capo_connectcases.types.tags.Tags"]
    """<p>A map of key-value pairs that represent tags on a resource. Tags are used to organize, track, or control access for this resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetCaseRuleResponse:
    out: GetCaseRuleResponse = {}  # type: ignore[typeddict-item]
    if data.get("caseRuleId") is not None:
        out["case_rule_id"] = data["caseRuleId"]
    else:
        out["case_rule_id"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("caseRuleArn") is not None:
        out["case_rule_arn"] = data["caseRuleArn"]
    else:
        out["case_rule_arn"] = ""
    if data.get("rule") is not None:
        import capo_connectcases.types.case_rule_details

        out["rule"] = capo_connectcases.types.case_rule_details._deserialize_json(
            data["rule"]
        )
    else:
        out["rule"] = {"$unknown": {"name": ""}}
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("deleted") is not None:
        out["deleted"] = data["deleted"]
    else:
        out["deleted"] = False
    if data.get("createdTime") is not None:
        import capo_connectcases.types.created_time

        out["created_time"] = capo_connectcases.types.created_time._deserialize_json(
            data["createdTime"]
        )
    if data.get("lastModifiedTime") is not None:
        import capo_connectcases.types.last_modified_time

        out["last_modified_time"] = (
            capo_connectcases.types.last_modified_time._deserialize_json(
                data["lastModifiedTime"]
            )
        )
    if data.get("tags") is not None:
        import capo_connectcases.types.tags

        out["tags"] = capo_connectcases.types.tags._deserialize_json(data["tags"])
    return out
