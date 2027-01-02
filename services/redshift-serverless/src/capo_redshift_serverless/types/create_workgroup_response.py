"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#CreateWorkgroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.workgroup


class CreateWorkgroupResponse(TypedDict, closed=True):
    workgroup: NotRequired["capo_redshift_serverless.types.workgroup.Workgroup"]
    """<p>The created workgroup object.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateWorkgroupResponse:
    out: CreateWorkgroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("workgroup") is not None:
        import capo_redshift_serverless.types.workgroup

        out["workgroup"] = (
            capo_redshift_serverless.types.workgroup._deserialize_aws_json_1_1(
                data["workgroup"]
            )
        )
    return out
