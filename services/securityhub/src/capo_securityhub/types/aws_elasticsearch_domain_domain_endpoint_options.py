"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsElasticsearchDomainDomainEndpointOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.boolean
    import capo_securityhub.types.non_empty_string


class AwsElasticsearchDomainDomainEndpointOptions(TypedDict, closed=True):
    enforce_https: NotRequired["capo_securityhub.types.boolean.Boolean"]
    """<p>Whether to require that all traffic to the domain arrive over HTTPS.</p>"""
    tls_security_policy: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The TLS security policy to apply to the HTTPS endpoint of the OpenSearch domain.</p> <p>Valid values:</p> <ul> <li> <p> <code>Policy-Min-TLS-1-0-2019-07</code>, which supports TLSv1.0 and higher</p> </li> <li> <p> <code>Policy-Min-TLS-1-2-2019-07</code>, which only supports TLSv1.2</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsElasticsearchDomainDomainEndpointOptions) -> dict:
    out: dict = {}
    if "enforce_https" in value:
        out["EnforceHTTPS"] = value["enforce_https"]
    if "tls_security_policy" in value:
        out["TLSSecurityPolicy"] = value["tls_security_policy"]
    return out


def _deserialize_json(data: dict) -> AwsElasticsearchDomainDomainEndpointOptions:
    out: AwsElasticsearchDomainDomainEndpointOptions = {}  # type: ignore[typeddict-item]
    if data.get("EnforceHTTPS") is not None:
        out["enforce_https"] = data["EnforceHTTPS"]
    if data.get("TLSSecurityPolicy") is not None:
        out["tls_security_policy"] = data["TLSSecurityPolicy"]
    return out
