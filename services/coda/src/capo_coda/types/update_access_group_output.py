"""Generated from Smithy shape ``com.amazonaws.coda#UpdateAccessGroupOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_coda.errors import DeserializationError

if TYPE_CHECKING:
    import capo_coda.types.access_group_detail


class UpdateAccessGroupOutput(TypedDict, closed=True):
    access_group: "capo_coda.types.access_group_detail.AccessGroupDetail"
    """<p>The updated access group.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: UpdateAccessGroupOutput) -> dict:
    out: dict = {}
    import capo_coda.types.access_group_detail

    out["AccessGroup"] = capo_coda.types.access_group_detail.serialize_aws_json_1_0(
        value["access_group"]
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> UpdateAccessGroupOutput:
    out: UpdateAccessGroupOutput = {}  # type: ignore[typeddict-item]
    if data.get("AccessGroup") is not None:
        import capo_coda.types.access_group_detail

        out["access_group"] = (
            capo_coda.types.access_group_detail.deserialize_aws_json_1_0(
                data["AccessGroup"]
            )
        )
    else:
        raise DeserializationError("UpdateAccessGroupOutput.access_group required")
    return out
