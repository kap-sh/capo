"""Generated from Smithy shape ``com.amazonaws.backupgateway#UpdateHypervisorInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup_gateway.types.host
    import capo_backup_gateway.types.log_group_arn
    import capo_backup_gateway.types.name
    import capo_backup_gateway.types.password
    import capo_backup_gateway.types.server_arn
    import capo_backup_gateway.types.username


class UpdateHypervisorInput(TypedDict, closed=True):
    hypervisor_arn: "capo_backup_gateway.types.server_arn.ServerArn"
    """<p>The Amazon Resource Name (ARN) of the hypervisor to update.</p>"""
    host: NotRequired["capo_backup_gateway.types.host.Host"]
    """<p>The updated host of the hypervisor. This can be either an IP address or a fully-qualified domain name (FQDN).</p>"""
    username: NotRequired["capo_backup_gateway.types.username.Username"]
    """<p>The updated username for the hypervisor.</p>"""
    password: NotRequired["capo_backup_gateway.types.password.Password"]
    """<p>The updated password for the hypervisor.</p>"""
    name: NotRequired["capo_backup_gateway.types.name.Name"]
    """<p>The updated name for the hypervisor</p>"""
    log_group_arn: NotRequired["capo_backup_gateway.types.log_group_arn.LogGroupArn"]
    """<p>The Amazon Resource Name (ARN) of the group of gateways within the requested log.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UpdateHypervisorInput) -> dict:
    out: dict = {}
    out["HypervisorArn"] = value["hypervisor_arn"]
    if "host" in value:
        out["Host"] = value["host"]
    if "username" in value:
        out["Username"] = value["username"]
    if "password" in value:
        out["Password"] = value["password"]
    if "name" in value:
        out["Name"] = value["name"]
    if "log_group_arn" in value:
        out["LogGroupArn"] = value["log_group_arn"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateHypervisorInput) -> dict:
    out: dict = {}
    out["HypervisorArn"] = value["hypervisor_arn"]
    if "host" in value:
        out["Host"] = value["host"]
    if "username" in value:
        out["Username"] = value["username"]
    if "password" in value:
        out["Password"] = value["password"]
    if "name" in value:
        out["Name"] = value["name"]
    if "log_group_arn" in value:
        out["LogGroupArn"] = value["log_group_arn"]
    return out


def _redact_sensitive(value: UpdateHypervisorInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "username" in value:
        out["username"] = "*** Sensitive Data Redacted ***"
    if "password" in value:
        out["password"] = "*** Sensitive Data Redacted ***"
    return out
