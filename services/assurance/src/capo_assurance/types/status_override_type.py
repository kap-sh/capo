"""Generated from Smithy shape ``com.amazonaws.assurance#StatusOverrideType``."""

from typing import Literal, TypeAlias, cast

"""<p>A decision about whether a control or requirement applies to a project. Valid values:</p> <ul> <li> <p> <code>NOT_APPLICABLE</code> – The control or requirement doesn't apply to the project and is excluded from its outcome.</p> </li> <li> <p> <code>NONE</code> – Used only in requests, to remove the current decision. Never stored or returned.</p> </li> </ul>"""
StatusOverrideType: TypeAlias = Literal[
    "NOT_APPLICABLE",
    "NONE",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StatusOverrideType) -> str:
    return value


def _deserialize_cbor(data: str) -> StatusOverrideType:
    return cast(StatusOverrideType, data)
