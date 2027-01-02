"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ProtectedQueryDistributeOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cleanrooms.types.protected_query_member_output_list
    import capo_cleanrooms.types.protected_query_s3_output


class ProtectedQueryDistributeOutput(TypedDict, closed=True):
    s3: NotRequired[
        "capo_cleanrooms.types.protected_query_s3_output.ProtectedQueryS3Output"
    ]
    member_list: NotRequired[
        "capo_cleanrooms.types.protected_query_member_output_list.ProtectedQueryMemberOutputList"
    ]
    """<p> Contains the output results for each member location specified in the distribute output configuration. Each entry provides details about the result distribution to a specific collaboration member. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProtectedQueryDistributeOutput:
    out: ProtectedQueryDistributeOutput = {}  # type: ignore[typeddict-item]
    if data.get("s3") is not None:
        import capo_cleanrooms.types.protected_query_s3_output

        out["s3"] = capo_cleanrooms.types.protected_query_s3_output._deserialize_json(
            data["s3"]
        )
    if data.get("memberList") is not None:
        import capo_cleanrooms.types.protected_query_member_output_list

        out["member_list"] = (
            capo_cleanrooms.types.protected_query_member_output_list._deserialize_json(
                data["memberList"]
            )
        )
    return out
