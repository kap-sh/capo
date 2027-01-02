"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#ListingFailureMode``."""

from typing import Literal, TypeAlias, cast

"""<p>Specifies how the gateway handles an MCP server target that fails during a Model Context Protocol (MCP) list operation. Valid values include:</p> <ul> <li> <p> <code>FAIL_FAST</code> - The gateway stops listing at the failed target and returns an error without a pagination cursor. Targets after the failed target aren't listed.</p> </li> <li> <p> <code>SKIP_FAILED</code> - The gateway skips the failed target and continues listing the remaining targets. The response that skips a target returns no items for that target, includes a pagination cursor, and identifies the skipped target in <code>_meta.skippedTargets</code>.</p> </li> </ul>"""
ListingFailureMode: TypeAlias = Literal[
    "FAIL_FAST",
    "SKIP_FAILED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ListingFailureMode) -> str:
    return value


def _deserialize_json(data: str) -> ListingFailureMode:
    return cast(ListingFailureMode, data)
