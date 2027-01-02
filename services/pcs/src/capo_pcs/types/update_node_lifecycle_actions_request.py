"""Generated from Smithy shape ``com.amazonaws.pcs#UpdateNodeLifecycleActionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_pcs.types.node_lifecycle_stages
    import capo_pcs.types.script_caching_policy


class UpdateNodeLifecycleActionsRequest(TypedDict, closed=True):
    stages: "capo_pcs.types.node_lifecycle_stages.NodeLifecycleStages"
    """<p>The lifecycle stages where you configure scripts to run.</p>"""
    script_caching_policy: "capo_pcs.types.script_caching_policy.ScriptCachingPolicy"
    """<p>The caching policy for node lifecycle scripts. The default value is <code>CACHE_ONCE</code>. Valid values:</p> <ul> <li> <p> <code>CACHE_ONCE</code> – Downloads each script once and reuses it on subsequent boots.</p> </li> <li> <p> <code>REFRESH_ON_REBOOT</code> – Downloads each script on every boot.</p> </li> </ul>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UpdateNodeLifecycleActionsRequest) -> dict:
    out: dict = {}
    import capo_pcs.types.node_lifecycle_stages

    out["stages"] = capo_pcs.types.node_lifecycle_stages._serialize_aws_json_1_0(
        value["stages"]
    )
    import capo_pcs.types.script_caching_policy

    out["scriptCachingPolicy"] = (
        capo_pcs.types.script_caching_policy._serialize_aws_json_1_0(
            value.get("script_caching_policy", "CACHE_ONCE")
        )
    )
    return out
