"""Generated from Smithy shape ``com.amazonaws.rds#DeleteDataGroupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.data_group_identifier


class DeleteDataGroupMessage(TypedDict, closed=True):
    data_group_identifier: NotRequired[
        "capo_rds.types.data_group_identifier.DataGroupIdentifier"
    ]
    """<p>The data group to delete. You can specify:</p> <ul> <li> <p>The data group identifier.</p> </li> <li> <p>The data group ARN.</p> </li> </ul>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: DeleteDataGroupMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "data_group_identifier" in value:
        pairs.append(
            (f"{key_prefix}DataGroupIdentifier", str(value["data_group_identifier"]))
        )


def deserialize_query(el: Element) -> DeleteDataGroupMessage:
    out: DeleteDataGroupMessage = {}  # type: ignore[typeddict-item]
    child_data_group_identifier = el.find("DataGroupIdentifier")
    if child_data_group_identifier is not None:
        out["data_group_identifier"] = str(child_data_group_identifier.text or "")
    return out
