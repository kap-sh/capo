"""Generated from Smithy shape ``com.amazonaws.context#ResourceSubStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>Create milestones of a <code>DATABRICKS</code> or <code>SNOWFLAKE</code> connection, read together with <code>status</code>:</p> <ul> <li> <p> <code>GLUE_CONNECTION_CREATED</code> - AWS Glue is validating the AWS Glue connection.</p> </li> <li> <p> <code>GLUE_CONNECTION_VALIDATED</code> - AWS Glue validated the AWS Glue connection, and its AWS Glue status is <code>READY</code>. A connection created with <code>publish</code> set to <code>false</code> waits here.</p> </li> <li> <p> <code>SYNC_JOB_CREATED</code> - The sync catalog exists. AWS Glue is provisioning the catalog's managed crawler.</p> </li> </ul> <p>A <code>DELETING</code> connection keeps the milestone it had reached. Deletion has no milestones of its own.</p>"""
ResourceSubStatus: TypeAlias = Literal[
    "GLUE_CONNECTION_CREATED",
    "GLUE_CONNECTION_VALIDATED",
    "SYNC_JOB_CREATED",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ResourceSubStatus) -> str:
    return value


def deserialize_cbor(data: str) -> ResourceSubStatus:
    return cast(ResourceSubStatus, data)
