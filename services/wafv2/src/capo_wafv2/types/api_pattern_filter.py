"""Generated from Smithy shape ``com.amazonaws.wafv2#ApiPatternFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.api_pattern_domain_list
    import capo_wafv2.types.http_method_string
    import capo_wafv2.types.path_pattern_string
    import capo_wafv2.types.port_number


class ApiPatternFilter(TypedDict, closed=True):
    method: NotRequired["capo_wafv2.types.http_method_string.HttpMethodString"]
    """<p>The HTTP method that you want the filter to match. For example, <code>GET</code> or <code>POST</code>.</p>"""
    path_pattern: NotRequired["capo_wafv2.types.path_pattern_string.PathPatternString"]
    """<p>The normalized URI path that you want the filter to match. For example, <code>/api/v1/accounts/{id}</code>.</p>"""
    port: "capo_wafv2.types.port_number.PortNumber"
    """<p>The port that you want the filter to match. For example, <code>443</code>.</p>"""
    domains: NotRequired[
        "capo_wafv2.types.api_pattern_domain_list.ApiPatternDomainList"
    ]
    """<p>The domains that you want the filter to match. You can specify up to 10 domains.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ApiPatternFilter) -> dict:
    out: dict = {}
    if "method" in value:
        out["Method"] = value["method"]
    if "path_pattern" in value:
        out["PathPattern"] = value["path_pattern"]
    out["Port"] = value.get("port", 0)
    if "domains" in value:
        import capo_wafv2.types.api_pattern_domain_list

        out["Domains"] = (
            capo_wafv2.types.api_pattern_domain_list.serialize_aws_json_1_1(
                value["domains"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> ApiPatternFilter:
    out: ApiPatternFilter = {}  # type: ignore[typeddict-item]
    if data.get("Method") is not None:
        out["method"] = data["Method"]
    if data.get("PathPattern") is not None:
        out["path_pattern"] = data["PathPattern"]
    if data.get("Port") is not None:
        out["port"] = data["Port"]
    else:
        out["port"] = 0
    if data.get("Domains") is not None:
        import capo_wafv2.types.api_pattern_domain_list

        out["domains"] = (
            capo_wafv2.types.api_pattern_domain_list.deserialize_aws_json_1_1(
                data["Domains"]
            )
        )
    return out
