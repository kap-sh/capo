"""Generated from Smithy shape ``com.amazonaws.datazone#ListRulesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.asset_type_identifiers
    import capo_datazone.types.domain_id
    import capo_datazone.types.pagination_token
    import capo_datazone.types.project_ids
    import capo_datazone.types.rule_action
    import capo_datazone.types.rule_target_type
    import capo_datazone.types.rule_type


class ListRulesInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The ID of the domain in which the rules are to be listed.</p>"""
    target_type: "capo_datazone.types.rule_target_type.RuleTargetType"
    """<p>The target type of the rule.</p>"""
    target_identifier: "str"
    """<p>The target ID of the rule.</p>"""
    rule_type: NotRequired["capo_datazone.types.rule_type.RuleType"]
    """<p>The type of the rule.</p>"""
    action: NotRequired["capo_datazone.types.rule_action.RuleAction"]
    """<p>The action of the rule.</p>"""
    project_ids: NotRequired["capo_datazone.types.project_ids.ProjectIds"]
    """<p>The IDs of projects in which rules are to be listed.</p>"""
    asset_types: NotRequired[
        "capo_datazone.types.asset_type_identifiers.AssetTypeIdentifiers"
    ]
    """<p>The asset types of the rule.</p>"""
    data_product: NotRequired["bool"]
    """<p>The data product of the rule.</p>"""
    include_cascaded: NotRequired["bool"]
    """<p>Specifies whether to include cascading rules in the results.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of rules to return in a single call to <code>ListRules</code>. When the number of rules to be listed is greater than the value of <code>MaxResults</code>, the response contains a <code>NextToken</code> value that you can use in a subsequent call to <code>ListRules</code> to list the next set of rules.</p>"""
    next_token: NotRequired["capo_datazone.types.pagination_token.PaginationToken"]
    """<p>When the number of rules is greater than the default value for the <code>MaxResults</code> parameter, or if you explicitly specify a value for <code>MaxResults</code> that is less than the number of rules, the response includes a pagination token named <code>NextToken</code>. You can specify this <code>NextToken</code> value in a subsequent call to <code>ListRules</code> to list the next set of rules.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListRulesInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListRulesInput:
    out: ListRulesInput = {}  # type: ignore[typeddict-item]
    if data.get("domainIdentifier") is not None:
        out["domain_identifier"] = data["domainIdentifier"]
    else:
        out["domain_identifier"] = ""
    if data.get("targetType") is not None:
        import capo_datazone.types.rule_target_type

        out["target_type"] = capo_datazone.types.rule_target_type.deserialize_json(
            data["targetType"]
        )
    else:
        import typing

        out["target_type"] = typing.cast(
            "capo_datazone.types.rule_target_type.RuleTargetType", ""
        )
    if data.get("targetIdentifier") is not None:
        out["target_identifier"] = data["targetIdentifier"]
    else:
        out["target_identifier"] = ""
    if data.get("ruleType") is not None:
        import capo_datazone.types.rule_type

        out["rule_type"] = capo_datazone.types.rule_type.deserialize_json(
            data["ruleType"]
        )
    if data.get("action") is not None:
        import capo_datazone.types.rule_action

        out["action"] = capo_datazone.types.rule_action.deserialize_json(data["action"])
    if data.get("projectIds") is not None:
        import capo_datazone.types.project_ids

        out["project_ids"] = capo_datazone.types.project_ids.deserialize_json(
            data["projectIds"]
        )
    if data.get("assetTypes") is not None:
        import capo_datazone.types.asset_type_identifiers

        out["asset_types"] = (
            capo_datazone.types.asset_type_identifiers.deserialize_json(
                data["assetTypes"]
            )
        )
    if data.get("dataProduct") is not None:
        out["data_product"] = data["dataProduct"]
    if data.get("includeCascaded") is not None:
        out["include_cascaded"] = data["includeCascaded"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
