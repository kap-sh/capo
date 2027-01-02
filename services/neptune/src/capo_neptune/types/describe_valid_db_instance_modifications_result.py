"""Generated from Smithy shape ``com.amazonaws.neptune#DescribeValidDBInstanceModificationsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.valid_db_instance_modifications_message


class DescribeValidDBInstanceModificationsResult(TypedDict, closed=True):
    valid_db_instance_modifications_message: NotRequired[
        "capo_neptune.types.valid_db_instance_modifications_message.ValidDBInstanceModificationsMessage"
    ]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DescribeValidDBInstanceModificationsResult:
    out: DescribeValidDBInstanceModificationsResult = {}  # type: ignore[typeddict-item]
    child_valid_db_instance_modifications_message = el.find(
        "ValidDBInstanceModificationsMessage"
    )
    if child_valid_db_instance_modifications_message is not None:
        import capo_neptune.types.valid_db_instance_modifications_message

        out["valid_db_instance_modifications_message"] = (
            capo_neptune.types.valid_db_instance_modifications_message._deserialize_query(
                child_valid_db_instance_modifications_message
            )
        )
    return out
