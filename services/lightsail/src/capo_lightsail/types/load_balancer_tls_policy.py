"""Generated from Smithy shape ``com.amazonaws.lightsail#LoadBalancerTlsPolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.boolean
    import capo_lightsail.types.resource_name
    import capo_lightsail.types.string
    import capo_lightsail.types.string_list


class LoadBalancerTlsPolicy(TypedDict, closed=True):
    name: NotRequired["capo_lightsail.types.resource_name.ResourceName"]
    """<p>The name of the TLS security policy.</p>"""
    is_default: NotRequired["capo_lightsail.types.boolean.boolean"]
    """<p>A Boolean value that indicates whether the TLS security policy is the default.</p>"""
    description: NotRequired["capo_lightsail.types.string.string"]
    """<p>The description of the TLS security policy.</p>"""
    protocols: NotRequired["capo_lightsail.types.string_list.StringList"]
    """<p>The protocols used in a given TLS security policy.</p>"""
    ciphers: NotRequired["capo_lightsail.types.string_list.StringList"]
    """<p>The ciphers used by the TLS security policy.</p> <p>The ciphers are listed in order of preference.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LoadBalancerTlsPolicy:
    out: LoadBalancerTlsPolicy = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("isDefault") is not None:
        out["is_default"] = data["isDefault"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("protocols") is not None:
        import capo_lightsail.types.string_list

        out["protocols"] = capo_lightsail.types.string_list._deserialize_aws_json_1_1(
            data["protocols"]
        )
    if data.get("ciphers") is not None:
        import capo_lightsail.types.string_list

        out["ciphers"] = capo_lightsail.types.string_list._deserialize_aws_json_1_1(
            data["ciphers"]
        )
    return out
