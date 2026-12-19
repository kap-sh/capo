"""Generated from Smithy shape ``com.amazonaws.vpclattice#CreateServiceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.auth_type
    import capo_vpc_lattice.types.certificate_arn
    import capo_vpc_lattice.types.dns_entry
    import capo_vpc_lattice.types.idle_timeout_seconds
    import capo_vpc_lattice.types.max_request_duration_seconds
    import capo_vpc_lattice.types.service_arn
    import capo_vpc_lattice.types.service_custom_domain_name
    import capo_vpc_lattice.types.service_id
    import capo_vpc_lattice.types.service_name
    import capo_vpc_lattice.types.service_status


class CreateServiceResponse(TypedDict, closed=True):
    id: NotRequired["capo_vpc_lattice.types.service_id.ServiceId"]
    """<p>The ID of the service.</p>"""
    arn: NotRequired["capo_vpc_lattice.types.service_arn.ServiceArn"]
    """<p>The Amazon Resource Name (ARN) of the service.</p>"""
    name: NotRequired["capo_vpc_lattice.types.service_name.ServiceName"]
    """<p>The name of the service.</p>"""
    custom_domain_name: NotRequired[
        "capo_vpc_lattice.types.service_custom_domain_name.ServiceCustomDomainName"
    ]
    """<p>The custom domain name of the service.</p>"""
    certificate_arn: NotRequired[
        "capo_vpc_lattice.types.certificate_arn.CertificateArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the certificate.</p>"""
    status: NotRequired["capo_vpc_lattice.types.service_status.ServiceStatus"]
    """<p>The status. If the status is <code>CREATE_FAILED</code>, you must delete and recreate the service.</p>"""
    auth_type: NotRequired["capo_vpc_lattice.types.auth_type.AuthType"]
    """<p>The type of IAM policy.</p>"""
    idle_timeout_seconds: NotRequired[
        "capo_vpc_lattice.types.idle_timeout_seconds.IdleTimeoutSeconds"
    ]
    """<p>The amount of time, in seconds, that a connection can remain idle before VPC Lattice closes it.</p>"""
    max_request_duration_seconds: NotRequired[
        "capo_vpc_lattice.types.max_request_duration_seconds.MaxRequestDurationSeconds"
    ]
    """<p>The maximum amount of time, in seconds, that a request to the service can take before VPC Lattice ends it.</p>"""
    dns_entry: NotRequired["capo_vpc_lattice.types.dns_entry.DnsEntry"]
    """<p>The public DNS name of the service.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateServiceResponse) -> dict:
    out: dict = {}
    if "id" in value:
        out["id"] = value["id"]
    if "arn" in value:
        out["arn"] = value["arn"]
    if "name" in value:
        out["name"] = value["name"]
    if "custom_domain_name" in value:
        out["customDomainName"] = value["custom_domain_name"]
    if "certificate_arn" in value:
        out["certificateArn"] = value["certificate_arn"]
    if "status" in value:
        out["status"] = value["status"]
    if "auth_type" in value:
        out["authType"] = value["auth_type"]
    if "idle_timeout_seconds" in value:
        out["idleTimeoutSeconds"] = value["idle_timeout_seconds"]
    if "max_request_duration_seconds" in value:
        out["maxRequestDurationSeconds"] = value["max_request_duration_seconds"]
    if "dns_entry" in value:
        import capo_vpc_lattice.types.dns_entry

        out["dnsEntry"] = capo_vpc_lattice.types.dns_entry.serialize_json(
            value["dns_entry"]
        )
    return out


def deserialize_json(data: dict) -> CreateServiceResponse:
    out: CreateServiceResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("customDomainName") is not None:
        out["custom_domain_name"] = data["customDomainName"]
    if data.get("certificateArn") is not None:
        out["certificate_arn"] = data["certificateArn"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("authType") is not None:
        out["auth_type"] = data["authType"]
    if data.get("idleTimeoutSeconds") is not None:
        out["idle_timeout_seconds"] = data["idleTimeoutSeconds"]
    if data.get("maxRequestDurationSeconds") is not None:
        out["max_request_duration_seconds"] = data["maxRequestDurationSeconds"]
    if data.get("dnsEntry") is not None:
        import capo_vpc_lattice.types.dns_entry

        out["dns_entry"] = capo_vpc_lattice.types.dns_entry.deserialize_json(
            data["dnsEntry"]
        )
    return out
