"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#CreateSystemInstanceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.system_instance_summary


class CreateSystemInstanceResponse(TypedDict, closed=True):
    summary: NotRequired[
        "capo_iotthingsgraph.types.system_instance_summary.SystemInstanceSummary"
    ]
    """<p>The summary object that describes the new system instance.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateSystemInstanceResponse:
    out: CreateSystemInstanceResponse = {}  # type: ignore[typeddict-item]
    if data.get("summary") is not None:
        import capo_iotthingsgraph.types.system_instance_summary

        out["summary"] = (
            capo_iotthingsgraph.types.system_instance_summary._deserialize_aws_json_1_1(
                data["summary"]
            )
        )
    return out
