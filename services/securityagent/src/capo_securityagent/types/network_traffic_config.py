"""Generated from Smithy shape ``com.amazonaws.securityagent#NetworkTrafficConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.custom_header_list
    import capo_securityagent.types.network_traffic_rule_list


class NetworkTrafficConfig(TypedDict, closed=True):
    rules: NotRequired[
        "capo_securityagent.types.network_traffic_rule_list.NetworkTrafficRuleList"
    ]
    """<p>The list of network traffic rules that control which URLs are allowed or denied during testing.</p>"""
    custom_headers: NotRequired[
        "capo_securityagent.types.custom_header_list.CustomHeaderList"
    ]
    """<p>The list of custom HTTP headers to include in network traffic during testing.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: NetworkTrafficConfig) -> dict:
    out: dict = {}
    if "rules" in value:
        import capo_securityagent.types.network_traffic_rule_list

        out["rules"] = (
            capo_securityagent.types.network_traffic_rule_list._serialize_json(
                value["rules"]
            )
        )
    if "custom_headers" in value:
        import capo_securityagent.types.custom_header_list

        out["customHeaders"] = (
            capo_securityagent.types.custom_header_list._serialize_json(
                value["custom_headers"]
            )
        )
    return out


def _deserialize_json(data: dict) -> NetworkTrafficConfig:
    out: NetworkTrafficConfig = {}  # type: ignore[typeddict-item]
    if data.get("rules") is not None:
        import capo_securityagent.types.network_traffic_rule_list

        out["rules"] = (
            capo_securityagent.types.network_traffic_rule_list._deserialize_json(
                data["rules"]
            )
        )
    if data.get("customHeaders") is not None:
        import capo_securityagent.types.custom_header_list

        out["custom_headers"] = (
            capo_securityagent.types.custom_header_list._deserialize_json(
                data["customHeaders"]
            )
        )
    return out
