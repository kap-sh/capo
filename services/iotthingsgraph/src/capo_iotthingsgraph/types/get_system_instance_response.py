"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#GetSystemInstanceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.system_instance_description


class GetSystemInstanceResponse(TypedDict, closed=True):
    description: NotRequired[
        "capo_iotthingsgraph.types.system_instance_description.SystemInstanceDescription"
    ]
    """<p>An object that describes the system instance.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetSystemInstanceResponse:
    out: GetSystemInstanceResponse = {}  # type: ignore[typeddict-item]
    if data.get("description") is not None:
        import capo_iotthingsgraph.types.system_instance_description

        out["description"] = (
            capo_iotthingsgraph.types.system_instance_description._deserialize_aws_json_1_1(
                data["description"]
            )
        )
    return out
