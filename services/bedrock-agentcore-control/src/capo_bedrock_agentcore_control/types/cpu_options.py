"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#CpuOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.nested_virtualization


class CpuOptions(TypedDict, closed=True):
    nested_virtualization: NotRequired[
        "capo_bedrock_agentcore_control.types.nested_virtualization.NestedVirtualization"
    ]
    """<p>Specifies whether your agents can use hardware virtualization on their instances. The following values are possible:</p> <ul> <li> <p> <code>ENABLED</code> – Your agents can use hardware virtualization on their instances. To use this value, choose the <code>LINUX_X86_64</code> operating system and instance types that support nested virtualization.</p> </li> <li> <p> <code>DISABLED</code> – Your agents can't use hardware virtualization on their instances. This is the default.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CpuOptions) -> dict:
    out: dict = {}
    if "nested_virtualization" in value:
        import capo_bedrock_agentcore_control.types.nested_virtualization

        out["nestedVirtualization"] = (
            capo_bedrock_agentcore_control.types.nested_virtualization._serialize_json(
                value["nested_virtualization"]
            )
        )
    return out


def _deserialize_json(data: dict) -> CpuOptions:
    out: CpuOptions = {}  # type: ignore[typeddict-item]
    if data.get("nestedVirtualization") is not None:
        import capo_bedrock_agentcore_control.types.nested_virtualization

        out["nested_virtualization"] = (
            capo_bedrock_agentcore_control.types.nested_virtualization._deserialize_json(
                data["nestedVirtualization"]
            )
        )
    return out
