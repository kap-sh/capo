"""Generated from Smithy shape ``com.amazonaws.devopsagent#SourceAwsOrgConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_devops_agent.errors import DeserializationError

if TYPE_CHECKING:
    import capo_devops_agent.types.org_source_deployment_state
    import capo_devops_agent.types.source_account_type
    import capo_devops_agent.types.source_aws_org_unit


class SourceAwsOrgConfiguration(TypedDict, closed=True):
    account_type: "capo_devops_agent.types.source_account_type.SourceAccountType"
    """<p>The account type for this configuration. For Amazon Web Services Organization-level configurations, this value is <code>source</code>.</p>"""
    organizational_unit: "capo_devops_agent.types.source_aws_org_unit.SourceAwsOrgUnit"
    """<p>The organizational units within the Amazon Web Services Organization that are targeted for source monitoring.</p>"""
    deployment_state: NotRequired[
        "capo_devops_agent.types.org_source_deployment_state.OrgSourceDeploymentState"
    ]
    """<p>The current deployment state of the Amazon Web Services Organization-wide source configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SourceAwsOrgConfiguration) -> dict:
    out: dict = {}
    import capo_devops_agent.types.source_account_type

    out["accountType"] = capo_devops_agent.types.source_account_type._serialize_json(
        value["account_type"]
    )
    import capo_devops_agent.types.source_aws_org_unit

    out["organizationalUnit"] = (
        capo_devops_agent.types.source_aws_org_unit._serialize_json(
            value["organizational_unit"]
        )
    )
    if "deployment_state" in value:
        import capo_devops_agent.types.org_source_deployment_state

        out["deploymentState"] = (
            capo_devops_agent.types.org_source_deployment_state._serialize_json(
                value["deployment_state"]
            )
        )
    return out


def _deserialize_json(data: dict) -> SourceAwsOrgConfiguration:
    out: SourceAwsOrgConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("accountType") is not None:
        import capo_devops_agent.types.source_account_type

        out["account_type"] = (
            capo_devops_agent.types.source_account_type._deserialize_json(
                data["accountType"]
            )
        )
    else:
        import typing

        out["account_type"] = typing.cast(
            "capo_devops_agent.types.source_account_type.SourceAccountType", ""
        )
    if data.get("organizationalUnit") is not None:
        import capo_devops_agent.types.source_aws_org_unit

        out["organizational_unit"] = (
            capo_devops_agent.types.source_aws_org_unit._deserialize_json(
                data["organizationalUnit"]
            )
        )
    else:
        raise DeserializationError(
            "SourceAwsOrgConfiguration.organizational_unit required"
        )
    if data.get("deploymentState") is not None:
        import capo_devops_agent.types.org_source_deployment_state

        out["deployment_state"] = (
            capo_devops_agent.types.org_source_deployment_state._deserialize_json(
                data["deploymentState"]
            )
        )
    return out


def _redact_sensitive(value: SourceAwsOrgConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "deployment_state" in value:
        import capo_devops_agent.types.org_source_deployment_state

        out["deployment_state"] = (
            capo_devops_agent.types.org_source_deployment_state._redact_sensitive(
                value["deployment_state"]
            )
        )
    return out
