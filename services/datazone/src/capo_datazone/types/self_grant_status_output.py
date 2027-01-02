"""Generated from Smithy shape ``com.amazonaws.datazone#SelfGrantStatusOutput``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_datazone.errors import DeserializationError
from capo_datazone.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_datazone.types.glue_self_grant_status_output
    import capo_datazone.types.redshift_self_grant_status_output


class SelfGrantStatusOutputGlueSelfGrantStatusMember(TypedDict, closed=True):
    glueSelfGrantStatus: (
        "capo_datazone.types.glue_self_grant_status_output.GlueSelfGrantStatusOutput"
    )


class SelfGrantStatusOutputRedshiftSelfGrantStatusMember(TypedDict, closed=True):
    redshiftSelfGrantStatus: "capo_datazone.types.redshift_self_grant_status_output.RedshiftSelfGrantStatusOutput"


SelfGrantStatusOutput: TypeAlias = (
    SelfGrantStatusOutputGlueSelfGrantStatusMember
    | SelfGrantStatusOutputRedshiftSelfGrantStatusMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SelfGrantStatusOutput:
    if data.get("glueSelfGrantStatus") is not None:
        import capo_datazone.types.glue_self_grant_status_output

        return {
            "glueSelfGrantStatus": capo_datazone.types.glue_self_grant_status_output._deserialize_json(
                data["glueSelfGrantStatus"]
            )
        }
    elif data.get("redshiftSelfGrantStatus") is not None:
        import capo_datazone.types.redshift_self_grant_status_output

        return {
            "redshiftSelfGrantStatus": capo_datazone.types.redshift_self_grant_status_output._deserialize_json(
                data["redshiftSelfGrantStatus"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("SelfGrantStatusOutput: no recognized variant key")
