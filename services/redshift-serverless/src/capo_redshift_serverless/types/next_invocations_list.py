"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#NextInvocationsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import datetime

NextInvocationsList: TypeAlias = list["datetime.datetime"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> NextInvocationsList:
    import capo_redshift_serverless.types._prelude.timestamp

    out: NextInvocationsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_redshift_serverless.types._prelude.timestamp._deserialize_aws_json_1_1(
                item
            )
        )
    return out
