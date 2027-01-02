"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#HostHeaderRewriteConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_load_balancing_v2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.rewrite_config_list


class HostHeaderRewriteConfig(TypedDict, closed=True):
    rewrites: NotRequired[
        "capo_elastic_load_balancing_v2.types.rewrite_config_list.RewriteConfigList"
    ]
    """<p>The host header rewrite transform. Each transform consists of a regular expression to match and a replacement string.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: HostHeaderRewriteConfig, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "rewrites" in value:
        import capo_elastic_load_balancing_v2.types.rewrite_config_list

        capo_elastic_load_balancing_v2.types.rewrite_config_list._serialize_query(
            value["rewrites"], pairs, f"{key_prefix}Rewrites"
        )


def _deserialize_query(el: Element) -> HostHeaderRewriteConfig:
    out: HostHeaderRewriteConfig = {}  # type: ignore[typeddict-item]
    child_rewrites = el.find("Rewrites")
    if child_rewrites is not None:
        import capo_elastic_load_balancing_v2.types.rewrite_config_list

        out["rewrites"] = (
            capo_elastic_load_balancing_v2.types.rewrite_config_list._deserialize_query(
                child_rewrites
            )
        )
    return out
