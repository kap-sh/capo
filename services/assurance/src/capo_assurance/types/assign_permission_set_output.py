"""Generated from Smithy shape ``com.amazonaws.assurance#AssignPermissionSetOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.assignment_id_list


class AssignPermissionSetOutput(TypedDict, closed=True):
    assignment_ids: "capo_assurance.types.assignment_id_list.AssignmentIdList"
    """<p>The unique identifiers of the permission set assignments.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AssignPermissionSetOutput) -> dict:
    out: dict = {}
    import capo_assurance.types.assignment_id_list

    out["assignmentIds"] = capo_assurance.types.assignment_id_list.serialize_cbor(
        value["assignment_ids"]
    )
    return out


def deserialize_cbor(data: dict) -> AssignPermissionSetOutput:
    out: AssignPermissionSetOutput = {}  # type: ignore[typeddict-item]
    if data.get("assignmentIds") is not None:
        import capo_assurance.types.assignment_id_list

        out["assignment_ids"] = (
            capo_assurance.types.assignment_id_list.deserialize_cbor(
                data["assignmentIds"]
            )
        )
    else:
        out["assignment_ids"] = []
    return out
