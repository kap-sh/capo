"""Generated from Smithy shape ``com.amazonaws.backupgateway#TestHypervisorConfigurationInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup_gateway.types.gateway_arn
    import capo_backup_gateway.types.host
    import capo_backup_gateway.types.password
    import capo_backup_gateway.types.username


class TestHypervisorConfigurationInput(TypedDict, closed=True):
    gateway_arn: "capo_backup_gateway.types.gateway_arn.GatewayArn"
    """<p>The Amazon Resource Name (ARN) of the gateway to the hypervisor to test.</p>"""
    host: "capo_backup_gateway.types.host.Host"
    """<p>The server host of the hypervisor. This can be either an IP address or a fully-qualified domain name (FQDN).</p>"""
    username: NotRequired["capo_backup_gateway.types.username.Username"]
    """<p>The username for the hypervisor.</p>"""
    password: NotRequired["capo_backup_gateway.types.password.Password"]
    """<p>The password for the hypervisor.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TestHypervisorConfigurationInput) -> dict:
    out: dict = {}
    out["GatewayArn"] = value["gateway_arn"]
    out["Host"] = value["host"]
    if "username" in value:
        out["Username"] = value["username"]
    if "password" in value:
        out["Password"] = value["password"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TestHypervisorConfigurationInput) -> dict:
    out: dict = {}
    out["GatewayArn"] = value["gateway_arn"]
    out["Host"] = value["host"]
    if "username" in value:
        out["Username"] = value["username"]
    if "password" in value:
        out["Password"] = value["password"]
    return out


def _redact_sensitive(value: TestHypervisorConfigurationInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "username" in value:
        out["username"] = "*** Sensitive Data Redacted ***"
    if "password" in value:
        out["password"] = "*** Sensitive Data Redacted ***"
    return out
