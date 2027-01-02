"""Generated from Smithy shape ``com.amazonaws.ec2#AdditionalDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.analysis_component
    import capo_ec2.types.analysis_component_list
    import capo_ec2.types.rule_group_rule_options_pair_list
    import capo_ec2.types.rule_group_type_pair_list
    import capo_ec2.types.rule_option_list
    import capo_ec2.types.string


class AdditionalDetail(TypedDict, closed=True):
    additional_detail_type: NotRequired["capo_ec2.types.string.String"]
    """<p>The additional detail code.</p>"""
    component: NotRequired["capo_ec2.types.analysis_component.AnalysisComponent"]
    """<p>The path component.</p>"""
    vpc_endpoint_service: NotRequired[
        "capo_ec2.types.analysis_component.AnalysisComponent"
    ]
    """<p>The VPC endpoint service.</p>"""
    rule_options: NotRequired["capo_ec2.types.rule_option_list.RuleOptionList"]
    """<p>The rule options.</p>"""
    rule_group_type_pairs: NotRequired[
        "capo_ec2.types.rule_group_type_pair_list.RuleGroupTypePairList"
    ]
    """<p>The rule group type.</p>"""
    rule_group_rule_options_pairs: NotRequired[
        "capo_ec2.types.rule_group_rule_options_pair_list.RuleGroupRuleOptionsPairList"
    ]
    """<p>The rule options.</p>"""
    service_name: NotRequired["capo_ec2.types.string.String"]
    """<p>The name of the VPC endpoint service.</p>"""
    load_balancers: NotRequired[
        "capo_ec2.types.analysis_component_list.AnalysisComponentList"
    ]
    """<p>The load balancers.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> AdditionalDetail:
    out: AdditionalDetail = {}  # type: ignore[typeddict-item]
    child_additional_detail_type = el.find("additionalDetailType")
    if child_additional_detail_type is not None:
        out["additional_detail_type"] = str(child_additional_detail_type.text or "")
    child_component = el.find("component")
    if child_component is not None:
        import capo_ec2.types.analysis_component

        out["component"] = capo_ec2.types.analysis_component._deserialize_ec2_query(
            child_component
        )
    child_vpc_endpoint_service = el.find("vpcEndpointService")
    if child_vpc_endpoint_service is not None:
        import capo_ec2.types.analysis_component

        out["vpc_endpoint_service"] = (
            capo_ec2.types.analysis_component._deserialize_ec2_query(
                child_vpc_endpoint_service
            )
        )
    child_rule_options = el.find("ruleOptionSet")
    if child_rule_options is not None:
        import capo_ec2.types.rule_option_list

        out["rule_options"] = capo_ec2.types.rule_option_list._deserialize_ec2_query(
            child_rule_options
        )
    child_rule_group_type_pairs = el.find("ruleGroupTypePairSet")
    if child_rule_group_type_pairs is not None:
        import capo_ec2.types.rule_group_type_pair_list

        out["rule_group_type_pairs"] = (
            capo_ec2.types.rule_group_type_pair_list._deserialize_ec2_query(
                child_rule_group_type_pairs
            )
        )
    child_rule_group_rule_options_pairs = el.find("ruleGroupRuleOptionsPairSet")
    if child_rule_group_rule_options_pairs is not None:
        import capo_ec2.types.rule_group_rule_options_pair_list

        out["rule_group_rule_options_pairs"] = (
            capo_ec2.types.rule_group_rule_options_pair_list._deserialize_ec2_query(
                child_rule_group_rule_options_pairs
            )
        )
    child_service_name = el.find("serviceName")
    if child_service_name is not None:
        out["service_name"] = str(child_service_name.text or "")
    child_load_balancers = el.find("loadBalancerSet")
    if child_load_balancers is not None:
        import capo_ec2.types.analysis_component_list

        out["load_balancers"] = (
            capo_ec2.types.analysis_component_list._deserialize_ec2_query(
                child_load_balancers
            )
        )
    return out
