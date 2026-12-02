"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#OrganizationRuleModeSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer_automation.types.organization_rule_mode_source_type


class OrganizationRuleModeSource(TypedDict, closed=True):
    source_type: "capo_compute_optimizer_automation.types.organization_rule_mode_source_type.OrganizationRuleModeSourceType"
    """<p>How the effective organization rule mode is supplied.</p> <ul> <li> <p> <code>Applied</code> - An organization enrollment configuration is on this organizational unit or account.</p> </li> <li> <p> <code>Inherited</code> - The organization enrollment configuration is on the parent organizational unit or root.</p> </li> <li> <p> <code>Direct</code> - The organization rule mode is set on the account itself, with no organization enrollment configuration applied.</p> </li> <li> <p> <code>Default</code> - No organization enrollment configuration applies, so the organization rule mode is None allowed.</p> </li> </ul>"""
    source_target_id: NotRequired["str"]
    """<p>The ID of the account, organizational unit (OU), or organization root that has the organization enrollment configuration. This field is omitted when <code>sourceType</code> is <code>Direct</code> or <code>Default</code>.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: OrganizationRuleModeSource) -> dict:
    out: dict = {}
    import capo_compute_optimizer_automation.types.organization_rule_mode_source_type

    out["sourceType"] = (
        capo_compute_optimizer_automation.types.organization_rule_mode_source_type.serialize_aws_json_1_0(
            value["source_type"]
        )
    )
    if "source_target_id" in value:
        out["sourceTargetId"] = value["source_target_id"]
    return out


def deserialize_aws_json_1_0(data: dict) -> OrganizationRuleModeSource:
    out: OrganizationRuleModeSource = {}  # type: ignore[typeddict-item]
    if data.get("sourceType") is not None:
        import capo_compute_optimizer_automation.types.organization_rule_mode_source_type

        out["source_type"] = (
            capo_compute_optimizer_automation.types.organization_rule_mode_source_type.deserialize_aws_json_1_0(
                data["sourceType"]
            )
        )
    else:
        import typing

        out["source_type"] = typing.cast(
            "capo_compute_optimizer_automation.types.organization_rule_mode_source_type.OrganizationRuleModeSourceType",
            "",
        )
    if data.get("sourceTargetId") is not None:
        out["source_target_id"] = data["sourceTargetId"]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: OrganizationRuleModeSource) -> dict:
    out: dict = {}
    import capo_compute_optimizer_automation.types.organization_rule_mode_source_type

    out["sourceType"] = (
        capo_compute_optimizer_automation.types.organization_rule_mode_source_type.serialize_cbor(
            value["source_type"]
        )
    )
    if "source_target_id" in value:
        out["sourceTargetId"] = value["source_target_id"]
    return out


def deserialize_cbor(data: dict) -> OrganizationRuleModeSource:
    out: OrganizationRuleModeSource = {}  # type: ignore[typeddict-item]
    if data.get("sourceType") is not None:
        import capo_compute_optimizer_automation.types.organization_rule_mode_source_type

        out["source_type"] = (
            capo_compute_optimizer_automation.types.organization_rule_mode_source_type.deserialize_cbor(
                data["sourceType"]
            )
        )
    else:
        import typing

        out["source_type"] = typing.cast(
            "capo_compute_optimizer_automation.types.organization_rule_mode_source_type.OrganizationRuleModeSourceType",
            "",
        )
    if data.get("sourceTargetId") is not None:
        out["source_target_id"] = data["sourceTargetId"]
    return out
