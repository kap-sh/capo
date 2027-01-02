"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#UpdateWorkgroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_redshift_serverless.errors import DeserializationError

if TYPE_CHECKING:
    import capo_redshift_serverless.types.workgroup


class UpdateWorkgroupResponse(TypedDict, closed=True):
    workgroup: "capo_redshift_serverless.types.workgroup.Workgroup"
    """<p>The updated workgroup object.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateWorkgroupResponse:
    out: UpdateWorkgroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("workgroup") is not None:
        import capo_redshift_serverless.types.workgroup

        out["workgroup"] = (
            capo_redshift_serverless.types.workgroup._deserialize_aws_json_1_1(
                data["workgroup"]
            )
        )
    else:
        raise DeserializationError("UpdateWorkgroupResponse.workgroup required")
    return out
