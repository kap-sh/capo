"""Generated from Smithy shape ``com.amazonaws.assurance#WorkflowType``."""

from typing import Literal, TypeAlias, cast

"""<p>How AWS Assurance evaluates a control. Valid values:</p> <ul> <li> <p> <code>automated-scan</code> – Evaluates the configuration of your AWS resources.</p> </li> <li> <p> <code>document</code> – Evaluates the evidence documents that you provide.</p> </li> <li> <p> <code>hybrid</code> – Evaluates both resource configuration and evidence documents.</p> </li> </ul>"""
WorkflowType: TypeAlias = Literal[
    "automated-scan",
    "document",
    "hybrid",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: WorkflowType) -> str:
    return value


def _deserialize_cbor(data: str) -> WorkflowType:
    return cast(WorkflowType, data)
