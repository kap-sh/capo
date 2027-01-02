"""Generated from Smithy shape ``com.amazonaws.emr#StepAdditionalInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.string
    import capo_emr.types.string_list


class StepAdditionalInfo(TypedDict, closed=True):
    resource_manager_application_ids: NotRequired[
        "capo_emr.types.string_list.StringList"
    ]
    """<p>The YARN application IDs associated with the step.</p>"""
    resource_manager: NotRequired["capo_emr.types.string.String"]
    """<p>The address of the YARN resource manager that processed the step.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StepAdditionalInfo:
    out: StepAdditionalInfo = {}  # type: ignore[typeddict-item]
    if data.get("ResourceManagerApplicationIds") is not None:
        import capo_emr.types.string_list

        out["resource_manager_application_ids"] = (
            capo_emr.types.string_list._deserialize_aws_json_1_1(
                data["ResourceManagerApplicationIds"]
            )
        )
    if data.get("ResourceManager") is not None:
        out["resource_manager"] = data["ResourceManager"]
    return out
