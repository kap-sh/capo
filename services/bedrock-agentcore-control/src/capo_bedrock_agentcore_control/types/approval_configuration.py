"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#ApprovalConfiguration``."""

from typing_extensions import TypedDict


class ApprovalConfiguration(TypedDict, closed=True):
    auto_approval: "bool"
    """<p>Whether registry records are auto-approved. When set to <code>true</code>, records are automatically approved upon creation. When set to <code>false</code> (the default), records require explicit approval for security purposes.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ApprovalConfiguration) -> dict:
    out: dict = {}
    out["autoApproval"] = value.get("auto_approval", False)
    return out


def _deserialize_json(data: dict) -> ApprovalConfiguration:
    out: ApprovalConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("autoApproval") is not None:
        out["auto_approval"] = data["autoApproval"]
    else:
        out["auto_approval"] = False
    return out
